import assert from "node:assert/strict";
import test from "node:test";
import { filterJobs } from "../src/filterJobs.js";

const jobs = [
  { title: "Data Analyst", company: "North Labs", city: "Pune" },
  { title: "Senior Analyst", company: "South Labs", city: "Mumbai" },
  { title: "Designer", company: "North Labs", city: "Pune" },
];

test("blank search retains every record in source order", () => {
  assert.deepEqual(filterJobs(jobs, "  ", ""), jobs);
});

test("partial titles ignore case and surrounding whitespace", () => {
  assert.deepEqual(filterJobs(jobs, "  AnAl  ", ""), jobs.slice(0, 2));
});

test("partial company search can match multiple nonadjacent records", () => {
  assert.deepEqual(filterJobs(jobs, "ORTH", ""), [jobs[0], jobs[2]]);
});

test("city and text filters apply together", () => {
  assert.deepEqual(filterJobs(jobs, "anal", "Mumbai"), [jobs[1]]);
  assert.deepEqual(filterJobs(jobs, "Design", "Mumbai"), []);
});
