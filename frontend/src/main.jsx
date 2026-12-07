import React, { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import { filterJobs } from "./filterJobs";
import "./styles.css";

function Brand() {
  return <span className="brand"><span className="brand-mark" aria-hidden="true"><i /></span>Jobfolio</span>;
}

function SearchFilters({ query, setQuery, city, setCity, cities, clear }) {
  return <section aria-label="Filter jobs" className="filters">
    <label>Search jobs
      <span className="search"><span className="magnifier" aria-hidden="true" />
        <input type="search" placeholder="Job title or company" value={query} onChange={e => setQuery(e.target.value)} />
      </span>
    </label>
    <label>City
      <select value={city} onChange={e => setCity(e.target.value)}>
        <option value="">All cities</option>
        {cities.map(name => <option key={name}>{name}</option>)}
      </select>
    </label>
    <button className="clear" onClick={clear} disabled={!query && !city}>Clear filters</button>
  </section>;
}

const dateFormat = new Intl.DateTimeFormat("en-GB", {
  day: "numeric", month: "short", year: "numeric", timeZone: "UTC"
});

function JobCard({ job }) {
  const initials = job.company.trim().split(/\s+/).slice(0, 2).map(word => word[0]).join("");
  const tone = job.company.charCodeAt(0) % 4;
  return <article className="card">
    <div className="company"><span aria-hidden="true" className={`initials tone-${tone}`}>{initials}</span>{job.company}</div>
    <h3>{job.title}</h3>
    <div className="tags">
      <span className="city"><i className="pin" aria-hidden="true" />{job.city}</span>
      <span aria-label={`Experience: ${job.experience}`}>{job.experience}</span>
    </div>
    <div className="posted">Posted <time dateTime={job.posted_on}>{dateFormat.format(new Date(job.posted_on))}</time></div>
  </article>;
}

function App() {
  const [jobs, setJobs] = useState([]);
  const [status, setStatus] = useState("loading");
  const [attempt, setAttempt] = useState(0);
  const [query, setQuery] = useState("");
  const [city, setCity] = useState("");
  useEffect(() => {
    const controller = new AbortController();
    async function fetchJobs() {
      try {
        const response = await fetch(import.meta.env.BASE_URL + "jobs.json", { signal: controller.signal });
        if (!response.ok) throw new Error("Feed unavailable");
        const records = await response.json();
        if (!Array.isArray(records)) throw new Error("Invalid feed");
        setJobs(records);
        setStatus("ready");
      } catch (error) {
        if (!controller.signal.aborted) setStatus("error");
      }
    }
    fetchJobs();
    return () => controller.abort();
  }, [attempt]);

  function clear() {
    setQuery("");
    setCity("");
  }
  const cities = [...new Set(jobs.map(job => job.city))].sort();
  const matches = filterJobs(jobs, query, city);

  return <>
    <header><div className="wrap mast"><Brand /><span className="edition">Fresher job feed</span></div></header>
    <main className="wrap">
      <section className="intro">
        <div><h1>Find your next<br /><em>opportunity.</em></h1>
          <p>Explore fictional fresher roles by title, company, or city.</p></div>
        <div className="art" aria-hidden="true"><div className="sheet back"></div><div className="sheet middle"></div><div className="sheet front"><b>↗</b><i /><i /></div></div>
      </section>
      <SearchFilters {...{ query, setQuery, city, setCity, cities, clear }} />
      <section aria-labelledby="results">
        <h2 id="results">Job listings <span role="status" className="count">{status === "ready" ? matches.length : "…"}</span></h2>
        {status === "loading" && <p role="status" className="state">Loading job listings…</p>}
        {status === "error" && <div className="state" role="alert"><h3>Couldn’t load the job feed</h3><button onClick={() => { setStatus("loading"); setAttempt(a => a + 1); }}>Retry</button></div>}
        {status === "ready" && (matches.length ? <div className="grid">{matches.map(job => <JobCard key={job.id} job={job} />)}</div> :
          <div className="state"><h3>No matching jobs</h3><p>Try another title, company, or city.</p><button onClick={clear}>Clear filters</button></div>)}
      </section>
    </main>
    <footer><div className="wrap"><Brand /><span>Fictional listings for the EventBeep engineering assignment.</span></div></footer>
  </>;
}
createRoot(document.getElementById("root")).render(<App />);
