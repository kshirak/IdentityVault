import { useState } from "react";

export default function KYC({ setUserId }) {
  const [form, setForm] = useState({
    name: "",
    dob: "",
    id_number: "",
  });

  const [document, setDocument] = useState(null);
  const [face, setFace] = useState(null);

  const handleSubmit = async () => {
    const data = new FormData();
    data.append("name", form.name);
    data.append("dob", form.dob);
    data.append("id_number", form.id_number);
    data.append("document", document);
    data.append("face", face);

    const res = await fetch("http://127.0.0.1:5000/verify", {
      method: "POST",
      body: data,
    });

    const result = await res.json();
    alert("Verified! User ID: " + result.user_id);
    setUserId(result.user_id);
  };

  return (
    <div>
      <h2>KYC Verification</h2>

      <input placeholder="Name" onChange={(e) => setForm({ ...form, name: e.target.value })} />
      <br />
      <input placeholder="DOB" onChange={(e) => setForm({ ...form, dob: e.target.value })} />
      <br />
      <input placeholder="ID Number" onChange={(e) => setForm({ ...form, id_number: e.target.value })} />
      <br />

      <input type="file" onChange={(e) => setDocument(e.target.files[0])} />
      <br />
      <input type="file" onChange={(e) => setFace(e.target.files[0])} />
      <br />

      <button onClick={handleSubmit}>Verify</button>
    </div>
  );
}