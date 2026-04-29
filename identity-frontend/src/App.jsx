import { useState } from "react";
import KYC from "./pages/KYC";
import Wallet from "./pages/Wallet";
import Bank from "./pages/Bank";

function App() {
  const [page, setPage] = useState("kyc");
  const [userId, setUserId] = useState(null);

  return (
    <div style={{ padding: "20px" }}>
      <h1>Digital Identity Wallet</h1>

      <button onClick={() => setPage("kyc")}>KYC</button>
      <button onClick={() => setPage("wallet")}>Wallet</button>
      <button onClick={() => setPage("bank")}>Bank App</button>

      {page === "kyc" && <KYC setUserId={setUserId} />}
      {page === "wallet" && <Wallet userId={userId} />}
      {page === "bank" && <Bank userId={userId} />}
    </div>
  );
}

export default App;