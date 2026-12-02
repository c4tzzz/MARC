import { readFileSync } from "node:fs";
import { join } from "node:path";
import { describe, expect, test } from "vitest";

import { validateDisclosure } from "../src/validator.js";

interface FixtureObject {
  id: string;
  carrier_object: string;
  marc_disclosure: Record<string, unknown>;
}

interface ExpectedAssociation {
  object_id: string;
  carrier_object: string;
  selected_action: string;
}

interface Fixture {
  task: { marc_disclosure: unknown };
  objects: FixtureObject[];
  expected_associations: ExpectedAssociation[];
}

const fixture = JSON.parse(
  readFileSync(
    join(process.cwd(), "interoperability", "a2a-marc-disclosure-lifecycle.json"),
    "utf8",
  ),
) as Fixture;

describe("experimental MARC-over-A2A lifecycle fixture", () => {
  test("validates disclosures and preserves expected associations", () => {
    expect(fixture.task.marc_disclosure).toBeNull();
    const objects = new Map(fixture.objects.map((item) => [item.id, item]));

    for (const item of fixture.objects) {
      expect(validateDisclosure(item.marc_disclosure), item.id).toEqual({
        valid: true,
        errors: [],
        warnings: [],
      });
    }

    for (const expected of fixture.expected_associations) {
      const item = objects.get(expected.object_id);
      expect(item).toBeDefined();
      expect(item?.carrier_object).toBe(expected.carrier_object);
      expect(item?.marc_disclosure.selected_action).toBe(expected.selected_action);
    }
  });
});
