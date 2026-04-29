export default function Bank({ userId }) {
  const useIdentity = async () => {
    const res = await fetch("http://127.0.0.1:5000/use-identity", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ user_id: userId, app_id: 101 }),
    });

    const result = await res.json();
    alert(result.message);
  };

  const giveConsent = async () => {
    await fetch("http://127.0.0.1:5000/consent", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        user_id: userId,
        app_id: 101,
        fields: ["name", "dob"],
      }),
    });

    alert("Consent given");
  };

  return (
    <div>
      <h2>Bank App</h2>

      <button onClick={giveConsent}>Give Consent</button>
      <br /><br />
      <button onClick={useIdentity}>Use Identity</button>
    </div>
  );
}