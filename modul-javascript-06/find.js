const arr = [
    {id: 1, name: "Vivo Phone", description: "This is Vivo Phone", price: 5000, color: "block"},
    {id: 2, name: "Iphone", description: "This is Iphone", price: 5000, color: "green"},
    {id: 3, name: "Vivo Phone", description: "This is Vivo Phone", price: 5000, color: "block"},
    {id: 4, name: "Relme", description: "This is Relme", price: 5000, color: "gray"},
    {id: 5, name: "Vivo Phone", description: "This is Vivo Phone", price: 5000, color: "block"},
]

// for(let i = 0; i < arr.length; i++){
//     console.log(arr[i]);
// }

for (let i = 0; i < arr.length; i++){
    let ans = arr[i];
    if(ans.id == 3){
        console.log(ans);
    }
}

const text = arr.find(pd => pd.id == 3);

console.log(text);