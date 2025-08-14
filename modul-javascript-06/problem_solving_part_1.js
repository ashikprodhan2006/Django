const arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28];

const sum = (arr) =>{
    let evenNumber = [];
    let oddNumber = [];

    for (let i = 0; i < arr.length; i++){
        const element = arr[i];

        if (element % 2 == 0){
            evenNumber.push(element);
        }
        else{
            oddNumber.push(element);
        }
    }
    return evenNumber;
}

const ans1 = sum(arr);

console.log(ans1);

const sums = (arr) =>{
    let evenNumber = [];
    let oddNumber = [];

    for (let i = 0; i < arr.length; i++){
        const element = arr[i];

        if (element % 2 == 0){
            evenNumber.push(element);
        }
        else{
            oddNumber.push(element);
        }
    }
    return oddNumber;
}

const ans2 = sums(arr);

console.log(ans2);