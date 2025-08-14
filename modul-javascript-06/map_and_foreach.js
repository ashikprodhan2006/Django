const arr = [
    {id: 1, name: "Vivo Phone", description: "This is Vivo Phone", price: 5000, color: "block"},
    {id: 2, name: "Iphone", description: "This is Iphone", price: 5000, color: "green"},
    {id: 3, name: "Vivo Phone", description: "This is Vivo Phone", price: 5000, color: "block"},
    {id: 4, name: "Relme", description: "This is Relme", price: 5000, color: "gray"},
    {id: 5, name: "Vivo Phone", description: "This is Vivo Phone", price: 5000, color: "block"},
]

const text = arr.map(pd => pd.id);
const texts = arr.map(pd => pd.id * 2);

console.log(text);
console.log(texts);

const arrs = [
    {id: 1, name: "Vivo Phone", description: "This is Vivo Phone", price: 5000, color: "block"},
    {id: 2, name: "Iphone", description: "This is Iphone", price: 5000, color: "green"},
    {id: 3, name: "Vivo Phone", description: "This is Vivo Phone", price: 5000, color: "block"},
    {id: 4, name: "Relme", description: "This is Relme", price: 5000, color: "gray"},
    {id: 5, name: "Vivo Phone", description: "This is Vivo Phone", price: 5000, color: "block"},
]

const ans = arrs.forEach(pd => pd);

const anss = arrs.forEach(pd =>{
    console.log(pd.id);
});

console.log(ans);
console.log(anss);