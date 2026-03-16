async function verifyAgent(){

    const data = {
        onchain_identity: document.getElementById("onchainIdentity").value === "true",
        age_months: Number(document.getElementById("ageMonths").value),
        successful_interactions: Number(document.getElementById("successfulInteractions").value),
        failed_interactions: Number(document.getElementById("failedInteractions").value),
        reputation_rating: Number(document.getElementById("reputationRating").value),
        attestations: Number(document.getElementById("attestations").value),
        decentralization_level: document.getElementById("decentralizationLevel").value,
        risk_flags: Number(document.getElementById("riskFlags").value)
    };

    const response = await fetch("http://127.0.0.1:8000/verify-agent", {
        method: "POST",
        headers:{
            "Content-Type":"application/json"
        },
        body: JSON.stringify(data)
    });

    const result = await response.json();

    document.getElementById("resultAgent").innerText =
        document.getElementById("agentName").value;

    document.getElementById("trustScore").innerText =
        result.trust_score;

    document.getElementById("trustStatus").innerText =
        result.status;

    const breakdownList = document.getElementById("breakdownList");
    breakdownList.innerHTML = "";

    for(const key in result.breakdown){
        const li = document.createElement("li");
        li.innerText = key + " : " + result.breakdown[key];
        breakdownList.appendChild(li);
    }
}