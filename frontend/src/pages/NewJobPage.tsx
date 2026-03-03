import { FormEvent, useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { createJob, listTemplates } from "../api/jobs";

export default function NewJobPage() {
  const [templates, setTemplates] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  useEffect(() => {
    listTemplates().then(setTemplates).catch(console.error);
  }, []);

  const onSubmit = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const form = e.currentTarget;
    const data = new FormData(form);
    setLoading(true);
    try {
      const job = await createJob(data);
      navigate(`/jobs/${job.id}`);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: 560 }}>
      <h1 style={{ fontSize: "1.5rem", fontWeight: 600, marginBottom: "1.5rem" }}>
        New Conversion
      </h1>
      <form onSubmit={onSubmit} style={{ display: "grid", gap: "1rem" }}>
        <div>
          <label style={{ display: "block", fontSize: 13, fontWeight: 500, marginBottom: 4 }}>
            DOCX file
          </label>
          <input name="docx_file" type="file" accept=".docx" required />
        </div>

        <div>
          <label style={{ display: "block", fontSize: 13, fontWeight: 500, marginBottom: 4 }}>
            BibTeX / RIS file (optional)
          </label>
          <input name="bib_file" type="file" accept=".bib,.ris" />
        </div>

        <div>
          <label style={{ display: "block", fontSize: 13, fontWeight: 500, marginBottom: 4 }}>
            Template
          </label>
          <select
            name="template_choice"
            required
            style={{
              width: "100%",
              padding: "0.4rem 0.5rem",
              borderRadius: 4,
              border: "1px solid #e5e7eb",
            }}
          >
            <option value="">Select...</option>
            {templates.map((t) => (
              <option key={t.id} value={t.id}>
                {t.name}
              </option>
            ))}
          </select>
        </div>

        <div>
          <label style={{ display: "block", fontSize: 13, fontWeight: 500, marginBottom: 4 }}>
            Target journal / venue name
          </label>
          <input
            type="text"
            name="journal_name"
            style={{
              width: "100%",
              padding: "0.4rem 0.5rem",
              borderRadius: 4,
              border: "1px solid #e5e7eb",
            }}
          />
        </div>

        <div>
          <label style={{ display: "block", fontSize: 13, fontWeight: 500, marginBottom: 4 }}>
            Special instructions
          </label>
          <textarea
            name="special_instructions"
            maxLength={300}
            rows={3}
            style={{
              width: "100%",
              padding: "0.4rem 0.5rem",
              borderRadius: 4,
              border: "1px solid #e5e7eb",
              resize: "vertical",
            }}
          />
        </div>

        <button
          type="submit"
          disabled={loading}
          style={{
            padding: "0.5rem 1.25rem",
            borderRadius: 999,
            border: "none",
            backgroundColor: "#020617",
            color: "#f9fafb",
            fontSize: 14,
            cursor: loading ? "default" : "pointer",
            opacity: loading ? 0.7 : 1,
          }}
        >
          {loading ? "Creating..." : "Convert"}
        </button>
      </form>
    </div>
  );
}

