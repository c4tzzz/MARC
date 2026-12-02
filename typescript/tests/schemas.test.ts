import { readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";
import Ajv2020 from "ajv/dist/2020.js";
import { describe, expect, test } from "vitest";

const root = process.cwd();

function load(path: string): unknown {
  return JSON.parse(readFileSync(path, "utf8"));
}

describe("JSON Schemas", () => {
  const ajv = new Ajv2020({ allErrors: true, strict: true });
  const core = ajv.compile(load(join(root, "schemas", "marc-core.schema.json")));
  const disclosure = ajv.compile(
    load(join(root, "schemas", "marc-disclosure.schema.json")),
  );
  const strictCore = ajv.compile(
    load(join(root, "schemas", "strict", "marc-core.strict.schema.json")),
  );
  const strictDisclosure = ajv.compile(
    load(join(root, "schemas", "strict", "marc-disclosure.strict.schema.json")),
  );

  test("compile as JSON Schema 2020-12", () => {
    expect(core).toBeTypeOf("function");
    expect(disclosure).toBeTypeOf("function");
    expect(strictCore).toBeTypeOf("function");
    expect(strictDisclosure).toBeTypeOf("function");
  });

  test("core schemas accept every positive example", () => {
    const directory = join(root, "examples", "valid");
    for (const filename of readdirSync(directory).sort()) {
      const record = load(join(directory, filename));
      expect(core(record), filename).toBe(true);
      expect(strictCore(record), filename).toBe(true);
    }
  });

  test("core schemas reject every negative example", () => {
    const directory = join(root, "examples", "invalid");
    for (const filename of readdirSync(directory).sort()) {
      const record = load(join(directory, filename));
      expect(core(record), filename).toBe(false);
      expect(strictCore(record), filename).toBe(false);
    }
  });

  test("disclosure schemas accept positive and reject negative examples", () => {
    for (const filename of readdirSync(join(root, "examples", "disclosure", "valid")).sort()) {
      const record = load(join(root, "examples", "disclosure", "valid", filename));
      expect(disclosure(record), filename).toBe(true);
      expect(strictDisclosure(record), filename).toBe(true);
    }
    for (const filename of readdirSync(join(root, "examples", "disclosure", "invalid")).sort()) {
      const record = load(join(root, "examples", "disclosure", "invalid", filename));
      expect(disclosure(record), filename).toBe(false);
      expect(strictDisclosure(record), filename).toBe(false);
    }
  });

  test("base schema permits extensions and strict schema requires x_ prefix", () => {
    const record = load(join(root, "examples", "valid", "answer.json")) as Record<
      string,
      unknown
    >;
    record.vendor_context = "example";
    expect(core(record)).toBe(true);
    expect(strictCore(record)).toBe(false);
    delete record.vendor_context;
    record.x_vendor_context = "example";
    expect(core(record)).toBe(true);
    expect(strictCore(record)).toBe(true);
  });
});
