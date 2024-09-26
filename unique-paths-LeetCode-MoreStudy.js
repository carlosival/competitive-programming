function uniquePathsHelper(currentRow,currentCol,rowIndex, colIndex,alreadyPath) {
  
    if( currentRow > rowIndex || currentCol > colIndex){ //Out of bounds invalid Path
        return 0;
    }
    else if(currentRow === rowIndex && currentCol === colIndex){
         return 1;
    }
    else if(alreadyPath[currentRow][currentCol]){
        return alreadyPath[currentRow][currentCol];
    }else{
    alreadyPath[currentRow][currentCol] = uniquePathsHelper(currentRow,currentCol+1,rowIndex,colIndex,alreadyPath) + uniquePathsHelper(currentRow+1,currentCol,rowIndex,colIndex,alreadyPath)
    return alreadyPath[currentRow][currentCol]
    }
}

/**
 * @param {number} m
 * @param {number} n
 * @return {number}
 */
 var uniquePaths = function(m, n) {
    // Init alreadyPath
    if(m === 1 && n === 1){
        return 0;
    }

    let alreadyPath = new Array(m)
    for(let i = 0; i < m; i++){
        alreadyPath[i] = new Array(n);
        for(let j =0; j < n; j++){
            alreadyPath[i][j] = null;
        }
    }

    uniquePathsHelper(0,0,m-1,n-1,alreadyPath)

    return alreadyPath[0][0];
};


let cant = uniquePaths(1,2);


console.log(cant)