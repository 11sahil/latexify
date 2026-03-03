import api from "./client";

export async function listJobs() {
  const res = await api.get("/jobs/");
  return res.data;
}

export async function getJob(id: string) {
  const res = await api.get(`/jobs/${id}/`);
  return res.data;
}

export async function getJobDownloads(id: string) {
  const res = await api.get(`/jobs/${id}/download/`);
  return res.data;
}

export async function listTemplates() {
  const res = await api.get("/templates/");
  return res.data;
}

export async function createJob(formData: FormData) {
  const res = await api.post("/jobs/", formData, {
    headers: { "Content-Type": "multipart/form-data" },
  });
  return res.data;
}

