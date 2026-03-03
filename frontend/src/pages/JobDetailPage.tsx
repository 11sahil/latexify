import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { getJob, getJobDownloads } from "../api/jobs";
import ProgressBar from "../components/ProgressBar";

export default function JobDetailPage() {
  const { id } = useParams();
  const [job, setJob] = useState<any | null>(null);
  const [downloads, setDownloads] = useState<any | null>(null);

  useEffect(() => {
    if (!id) return;

    let stopped = false;

    const fetchJob = async () => {
      try {
        const j = await getJob(id);
        if (!stopped) {
          setJob(j);
          if (["READY", "QA", "FAILED"].includes(j.status)) {
            const d = await getJobDownloads(id);
            setDownloads(d);
          }
        }
      } catch (err) {
        console.error(err);
      }
    };

    fetchJob();
    const interval = setInterval(fetchJob, 3000);

    return () => {
      stopped = true;
      clearInterval(interval);
    };
  }, [id]);

  if (!job) {
    return <div>Loading...</div>;
  }

  return (
    <div style={{ maxWidth: 640 }}>
      <h1 style={{ fontSize: "1.5rem", fontWeight: 600, marginBottom: "0.25rem" }}>
        Job {job.id?.slice(0, 8)}
      </h1>
      <ProgressBar status={job.status} />

      <div style={{ marginTop: "1.5rem", display: "grid", gap: "0.25rem", fontSize: 13 }}>
        <div>
          <span style={{ fontWeight: 500 }}>Template:</span> {job.template_choice?.name}
        </div>
        <div>
          <span style={{ fontWeight: 500 }}>Status:</span> {job.status}
        </div>
        <div>
          <span style={{ fontWeight: 500 }}>Created:</span>{" "}
          {job.created_at ? new Date(job.created_at).toLocaleString() : ""}
        </div>
      </div>

      {downloads && (
        <div style={{ marginTop: "1.5rem", display: "flex", gap: "0.75rem" }}>
          {downloads.pdf_url && (
            <a
              href={downloads.pdf_url}
              style={{
                padding: "0.4rem 0.9rem",
                borderRadius: 999,
                backgroundColor: "#020617",
                color: "#f9fafb",
                fontSize: 13,
              }}
            >
              Download PDF
            </a>
          )}
          {downloads.zip_url && (
            <a
              href={downloads.zip_url}
              style={{
                padding: "0.4rem 0.9rem",
                borderRadius: 999,
                backgroundColor: "#f9fafb",
                border: "1px solid #e5e7eb",
                color: "#0f172a",
                fontSize: 13,
              }}
            >
              Download LaTeX Project (.zip)
            </a>
          )}
        </div>
      )}

      {job.qa_report && (
        <div style={{ marginTop: "2rem" }}>
          <h2 style={{ fontSize: "1rem", fontWeight: 600, marginBottom: "0.5rem" }}>
            QA Report
          </h2>
          <pre
            style={{
              backgroundColor: "#f8fafc",
              borderRadius: 6,
              padding: "0.75rem 0.9rem",
              fontSize: 12,
              whiteSpace: "pre-wrap",
              border: "1px solid #e5e7eb",
            }}
          >
            {job.qa_report}
          </pre>
        </div>
      )}

      {job.last_error && (
        <div style={{ marginTop: "0.75rem", fontSize: 12, color: "#dc2626" }}>
          Last error: {job.last_error}
        </div>
      )}
    </div>
  );
}

