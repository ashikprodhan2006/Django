const arr = [
    {id: 1, name: "Vivo Phone", description: "This is Vivo Phone", price: 5000, color: "black"},
    {id: 2, name: "Iphone", description: "This is Iphone", price: 5000, color: "green"},
    {id: 3, name: "Vivo Phone", description: "This is Vivo Phone", price: 5000, color: "black"},
    {id: 4, name: "Relme", description: "This is Relme", price: 5000, color: "gray"},
    {id: 5, name: "Vivo Phone", description: "This is Vivo Phone", price: 5000, color: "black"},
]

const text = arr.filter(pd => pd.color == "black");

console.log(text);