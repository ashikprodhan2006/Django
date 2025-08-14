var text = "tamim";
var frens = [
    "ashik", 4, "sakib", text, {name: "liton"}, "rakib", ["raton", 8], "raful islam"
];


for(var i = 1; i <= frens.length; i++){
    console.log(i);
}

for (var i = 0; i < frens.length; i++){
    var ans = frens[i];

    if (ans == "tamim"){
        console.log("YES Sir");
    }
    else{
        console.log("NO Sir");
    }
}

var flog = false;
for(var i = 0; i < frens.length; i++){
    var rel = frens[i];
    if (rel == "sakib"){
        flog = true;
    }
}

if (flog == true){
    console.log("YES sir");
}
else{
    console.log("NO sir");
}

var flog = false;
for(var i = 0; i < frens.length; i++){
    var rel = frens[i];
    if (rel == "sakibs"){
        flog = true;
    }
}

if (flog == true){
    console.log("YES sir");
}
else{
    console.log("NO sir");
}