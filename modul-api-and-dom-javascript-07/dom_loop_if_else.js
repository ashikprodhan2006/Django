const allBox = document.getElementsByClassName("box");

for(let i = 0; i < allBox.length; i++){
    const ans = allBox[i];

    // console.log(ans);
    ans.style.backgroundColor = "green";
    ans.style.color = "white";

    if (ans.innerText == "Box-5"){
        ans.style.backgroundColor = "red";

    }
}