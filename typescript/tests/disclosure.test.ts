import { readFileSync } from "node:fs";
import { join } from "node:path";
import { describe, expect, test } from "vitest";

import { projectDisclosure } from "../src/disclosure.js";
import { validateDisclosure } from "../src/validator.js";

const answerRecord = JSON.parse(
  readFileSync(join(process.cwd(), "examples", "valid", "answer.json"), "utf8"),
) as Record<string, unknown>;

describe("MARC-Disclosure", () => {
  test("projects deterministic public fields without numeric scores", () => {
    const disclosure = projectDisclosure(
      answerRecord,
      "The documented behavior is supported.",
    );
    expect(disclosure).toEqual({
      answer: "The documented behavior is supported.",
      confidence_band: "high",
      confidence_target: "answer",
      uncertainty_source: "missing_evidence",
      recommended_next_step: "review the cited sources",
      selected_action: "ANSWER",
    });
    expect(validateDisclosure(disclosure).valid).toBe(true);
    expect(disclosure).not.toHaveProperty("pre_capability");
    expect(disclosure).not.toHaveProperty("post_answer_confidence");
    expect(disclosure).not.toHaveProperty("uncertainty");
  });

  test("can omit the optional selected action", () => {
    const disclosure = projectDisclosure(answerRecord, "A concise answer.", {
      includeSelectedAction: false,
    });
    expect(disclosure).not.toHaveProperty("selected_action");
    expect(validateDisclosure(disclosure).valid).toBe(true);
  });


  test("rejects ANSWER with a non-answer confidence target", () => {
    const result = validateDisclosure({
      answer: "The result is available.",
      confidence_band: "high",
      confidence_target: "direct_answer_suitability",
      uncertainty_source: "missing_evidence",
      recommended_next_step: "review the supporting evidence",
      selected_action: "ANSWER",
    });
    expect(result).toEqual({
      valid: false,
      errors: ['confidence_target must be "answer" for ANSWER'],
      warnings: [],
    });
  });

  test("uses the same extension policy in disclosure validation", () => {
    const record = {
      answer: "A result.",
      confidence_band: "high",
      confidence_target: "answer",
      uncertainty_source: "missing_evidence",
      recommended_next_step: "review the result",
      selected_action: "ANSWER",
      vendor_context: "example",
    };
    expect(validateDisclosure(record)).toEqual({
      valid: true,
      errors: [],
      warnings: ['extension field should use the "x_" prefix: vendor_context'],
    });
    expect(validateDisclosure(record, { strict: true }).errors).toEqual([
      "unknown field: vendor_context",
    ]);
  });

  test("rejects an invalid source record", () => {
    expect(() =>
      projectDisclosure({ ...answerRecord, primary_source: "none" }, "An answer"),
    ).toThrow("invalid MARC-Core record");
  });
});
