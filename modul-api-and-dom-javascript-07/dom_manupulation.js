
document.getElementById("handleADD").addEventListener("click", (event) =>{
    const ans = document.getElementById("srcBoox").value;

    const element = document.getElementById("conment-contenir");

    const P = document.createElement("p");

    P.innerText = ans;

    element.appendChild(P);

    document.getElementById("srcBoox").value = "";

    // console.log(P);
});