
document.getElementById("handleADD").addEventListener("click", (event) =>{
    const ans = document.getElementById("srcBoox").value;

    const element = document.getElementById("conment-contenir");

    const P = document.createElement("p");
    P.classList.add("child");
    P.innerText = ans;

    element.appendChild(P);

    document.getElementById("srcBoox").value = "";

    const allElement = document.getElementsByClassName("child");

    // console.log(allElement);

    // for (let i = 0; i < allElement.length; i++){
    //     const element = allElement[i];

    //     console.log(element);
    // }

    // for(const element of allElement){
    //     console.log(element);
    // }

    for(const element of allElement){
        element.addEventListener("child", (e) =>{
            // console.log(e.target);
            // console.log(e.target.parentNode);
            e.target.parentNode.removeChild(element);
        });
    }
});