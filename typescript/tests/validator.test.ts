import { readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";
import { describe, expect, test } from "vitest";

import { validateCore } from "../src/validator.js";

const root = process.cwd();

function load(path: string): unknown {
  return JSON.parse(readFileSync(path, "utf8"));
}

describe("validateCore", () => {
  test("accepts every positive example without warnings", () => {
    const directory = join(root, "examples", "valid");
    for (const filename of readdirSync(directory).sort()) {
      const result = validateCore(load(join(directory, filename)));
      expect(result, filename).toEqual({ valid: true, errors: [], warnings: [] });
    }
  });

  test("rejects every negative example", () => {
    const directory = join(root, "examples", "invalid");
    for (const filename of readdirSync(directory).sort()) {
      const result = validateCore(load(join(directory, filename)));
      expect(result.valid, filename).toBe(false);
      expect(result.errors.length, filename).toBeGreaterThan(0);
    }
  });

  test("reports SHOULD mismatches as warnings", () => {
    const record = load(join(root, "examples", "valid", "retrieve.json")) as Record<
      string,
      unknown
    >;
    record.remediability = "none";
    expect(validateCore(record)).toEqual({
      valid: true,
      errors: [],
      warnings: ['remediability should be "retrieval" for RETRIEVE'],
    });
  });

  test("does not require uncertainty scores to sum to one", () => {
    const record = load(join(root, "examples", "valid", "clarify.json")) as {
      uncertainty: Record<string, number>;
    };
    const total = Object.values(record.uncertainty).reduce((sum, value) => sum + value, 0);
    expect(total).toBeGreaterThan(1);
    expect(validateCore(record).valid).toBe(true);
  });

  test("accepts x_ extensions without warnings", () => {
    const record = load(join(root, "examples", "valid", "answer.json")) as Record<
      string,
      unknown
    >;
    record.x_deployment_trace = { opaque: true };
    expect(validateCore(record)).toEqual({ valid: true, errors: [], warnings: [] });
  });

  test("warns on non-prefixed extensions by default and rejects them in strict mode", () => {
    const record = load(join(root, "examples", "valid", "answer.json")) as Record<
      string,
      unknown
    >;
    record.future_field = true;
    expect(validateCore(record)).toEqual({
      valid: true,
      errors: [],
      warnings: ['extension field should use the "x_" prefix: future_field'],
    });
    expect(validateCore(record, { strict: true }).errors).toContain(
      "unknown field: future_field",
    );
  });

  test("reports non-normative reference integrity warnings", () => {
    const record = load(join(root, "examples", "valid", "answer.json")) as Record<
      string,
      unknown
    >;
    record.secondary_source = record.primary_source;
    record.parent_decision_id = record.decision_id;
    record.iteration = 3;
    record.max_iterations = 1;
    expect(validateCore(record).warnings).toEqual([
      "secondary_source should differ from primary_source",
      "parent_decision_id should differ from decision_id",
      "iteration exceeds max_iterations",
    ]);
  });

  test("reference size limits are warnings by default and errors in strict mode", () => {
    const record = load(join(root, "examples", "valid", "answer.json")) as Record<
      string,
      unknown
    >;
    record.recommended_next_step = "x".repeat(281);
    expect(validateCore(record).warnings).toEqual([
      "recommended_next_step exceeds the reference-profile maximum of 280 characters",
    ]);
    expect(validateCore(record, { strict: true }).errors).toEqual([
      "recommended_next_step exceeds the reference-profile maximum of 280 characters",
    ]);
  });
});
