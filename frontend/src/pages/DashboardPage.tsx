import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { listJobs } from "../api/jobs";

export default function DashboardPage() {
  const [jobs, setJobs] = useState<any[]>([]);

  useEffect(() => {
    listJobs().then(setJobs).catch(console.error);
  }, []);

  return (
    <div>
      <div style={{ display: "flex", justifyContent: "space-between", marginBottom: "1.5rem" }}>
        <h1 style={{ fontSize: "1.5rem", fontWeight: 600 }}>Your Conversions</h1>
        <Link
          to="/new"
          style={{
            padding: "0.5rem 1rem",
            borderRadius: 999,
            backgroundColor: "#020617",
            color: "#f9fafb",
            fontSize: 14,
          }}
        >
          New Conversion
        </Link>
      </div>
      <table style={{ width: "100%", fontSize: 13 }}>
        <thead>
          <tr style={{ borderBottom: "1px solid #e5e7eb" }}>
            <th style={{ textAlign: "left", padding: "0.5rem 0" }}>ID</th>
            <th style={{ textAlign: "left", padding: "0.5rem 0" }}>Template</th>
            <th style={{ textAlign: "left", padding: "0.5rem 0" }}>Status</th>
            <th style={{ textAlign: "left", padding: "0.5rem 0" }}>Created</th>
          </tr>
        </thead>
        <tbody>
          {jobs.map((job) => (
            <tr key={job.id} style={{ borderBottom: "1px solid #e5e7eb" }}>
              <td style={{ padding: "0.5rem 0" }}>
                <Link to={`/jobs/${job.id}`} style={{ color: "#0f172a", textDecoration: "underline" }}>
                  {job.id.slice(0, 8)}
                </Link>
              </td>
              <td style={{ padding: "0.5rem 0" }}>{job.template_choice?.name}</td>
              <td style={{ padding: "0.5rem 0" }}>{job.status}</td>
              <td style={{ padding: "0.5rem 0" }}>
                {job.created_at ? new Date(job.created_at).toLocaleString() : ""}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

