// Nano Banana API from Node.js 18+ (no dependencies).  RUNBLOB_API_KEY=... node examples/generate.mjs
const API = "https://platform.runblob.io/v1/gemini";
const headers = { Authorization: `Bearer ${process.env.RUNBLOB_API_KEY}`, "Content-Type": "application/json" };

const task = await fetch(`${API}/generate`, {
  method: "POST",
  headers: { ...headers, "Idempotency-Key": crypto.randomUUID() },
  body: JSON.stringify({
    prompt: "Product shot of a matte black headphone on a marble pedestal, soft studio light",
    model: "pro",          // "nano-banana-3" as soon as it is live on Runblob
    quality: "2k",
    aspect_ratio: "4:5",
  }),
}).then((r) => r.json());

for (;;) {
  const s = await fetch(`${API}/generations/${task.task_uuid}`, { headers }).then((r) => r.json());
  if (s.status === "completed") { console.log(s.result_image_url); break; }
  if (s.status === "failed") throw new Error(s.message);
  await new Promise((r) => setTimeout(r, 5000));
}
