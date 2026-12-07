export function filterJobs(jobs, query, city) {
  const term = query.trim().toLowerCase();
  return jobs.filter(job =>
    (!city || job.city === city) &&
    (job.title.toLowerCase().includes(term) || job.company.toLowerCase().includes(term))
  );
}
