const num = {
    name : "korim khan",
    age : 20,
    arr : ["rakib", "tamim khan", 30, "raton khan"],
}

const text = num;
const rel = num.name;
const ages = num.age;
const {name, age} = num;


console.log(text.arr);
console.log(rel);
console.log(ages);
console.log(name);
console.log(age);


// const box_array = ["rakib", "tamim khan", 30, "raton khan"];

// const [name, name1, age, name2] = box_array;

// console.log(name, name1, age, name2);

const box_array = ["rakib", "tamim khan", 30, "raton khan"];

const [a, b, c, d] = box_array;

console.log(a, b, c, d);