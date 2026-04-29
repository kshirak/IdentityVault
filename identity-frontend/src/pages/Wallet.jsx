import { useEffect, useState } from "react";

export default function Wallet({ userId }) {
  const [data, setData] = useState(null);

  useEffect(() => {
    if (!userId) return;

    fetch(`http://127.0.0.1:5000/wallet/${userId}`)
      .then((res) => res.json())
      .then(setData);
  }, [userId]);

  if (!userId) return <p>No user yet</p>;
  if (!data) return <p>Loading...</p>;

  return (
    <div>
      <h2>Wallet</h2>
      <p>Name: {data.name}</p>
      <p>DOB: {data.dob}</p>
      <p>Verified: {data.verified ? "Yes" : "No"}</p>
      <p>Hash: {data.hash}</p>
    </div>
  );
}