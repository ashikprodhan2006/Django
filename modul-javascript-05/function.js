function sum(num1, num2){
    var rel = num1 + num2;

    console.log(typeof rel);
    console.log(typeof parseFloat(rel));
    console.log(typeof parseInt(rel));
}

sum(20, 30);
sum("sakib", "tamim");