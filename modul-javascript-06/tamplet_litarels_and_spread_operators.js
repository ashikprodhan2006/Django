const tmp = "bangladesh";

const rel = "I love japan" + tmp + " my name is ashik";

console.log(rel);


const ans = "bangladesh";

const rels = `I love japan ${ans} my name is ashik`;

console.log(rels);


const arr = [1, 2, 3, 4, 5, 6, 7, 8, 9];

const arrs = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19];

console.log(arr, arrs);
console.log([arr, arrs]);
console.log(...arr);
console.log([...arr, ...arrs]);
console.log(...arr, ...arrs);