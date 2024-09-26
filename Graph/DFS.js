function dfs(current,process,already){
    if(current === process.length) return; // There is nothing more to process
    // do something with the elem
    console.log(process[current])

    // add other elements to process if isn't already process
    for(elem of process[current]){
        if(!already.has(elem)) process.push(elem)
    }

    // call the function with the next element to process
    dfs(++current,process,already)
}