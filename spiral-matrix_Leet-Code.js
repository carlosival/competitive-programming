function spiralOrderDFS(matrix) {
    if(matrix.length === 0){
      return [];
    }
    let res = [];
    
    // Inicializar Visited Array
    let already = new Array(matrix.length);
    for(let i = 0; i < already.length; i++){
        already[i] = new Array(matrix[0].length);
        for(let j =0; j < already[i].length; j++){
            already[i][j] = false;
        }
    }

    SpiralOrderTravelsalDFS(matrix,already,matrix.length-1,matrix[0].length-1,0,0,1,res)
    
    return res;
}


function canGoRight(already_visited, row, col, row_pos, col_pos){
 return col_pos + 1 <= col && !already_visited[row_pos][col_pos +1]? true : false;
}

function canGoLeft(already_visited, row, col, row_pos, col_pos){
    return col_pos -1 >= 0 && !already_visited[row_pos][col_pos -1]? true : false;
}

function canGoDown(already_visited,row, col, row_pos, col_pos){
    return row_pos + 1 <= row && !already_visited[row_pos + 1][col_pos]? true : false;
}

function canGoUp(already_visited,row, col, row_pos, col_pos){
    return row_pos -1 >= 0 && !already_visited[row_pos -1][col_pos]? true : false;
}

function canGoNext(dir,already_visited,row, col, row_pos, col_pos ){
    // Return del 0 al 4 siendo cero que no puede ir a ninguna direccion 1 right,2 down, 3 left, 4 up
    if(dir === 1 && canGoRight(already_visited,row, col, row_pos, col_pos)){
        return 1;
    }

    if(dir === 1 && !canGoRight(already_visited,row, col, row_pos, col_pos) && canGoDown(already_visited,row, col, row_pos, col_pos)){
        return 2;
    }
    
    if(dir === 2 && canGoDown(already_visited,row, col, row_pos, col_pos)){
        return 2;
    }

    if(dir === 2 && !canGoDown(already_visited,row, col, row_pos, col_pos) && canGoLeft(already_visited,row, col, row_pos, col_pos)){
        return 3;
    }

    if(dir === 3 && canGoLeft(already_visited,row, col, row_pos, col_pos)){
        return 3;
    }

    if(dir === 3 && !canGoLeft(already_visited,row, col, row_pos, col_pos) && canGoUp(already_visited,row, col, row_pos, col_pos)){
        return 4;
    }


    if(dir === 4 && canGoUp(already_visited,row, col, row_pos, col_pos)){
        return 4;
    }

    if(dir === 4 && !canGoUp(already_visited,row, col, row_pos, col_pos) && canGoRight(already_visited,row, col, row_pos, col_pos)){
        return 1;
    }


    return 0;
}



function SpiralOrderTravelsalDFS(matrix,already,row,col,curr_row,curr_col,dir,res){
  
   let dir_next = canGoNext(dir,already,row,col,curr_row,curr_col);

  if(!dir_next){
      // add the last value to the result and end 
      console.log(matrix[curr_row][curr_col])
      res.push(matrix[curr_row][curr_col]) 
      // return
  }else{
    let next_row = curr_row;
    let next_col = curr_col; 
    if(dir_next === 1){
       next_col++;
    }

    if(dir_next === 2){
        next_row++;
     }

     if(dir_next === 3){
        next_col--;
     }
     
     if(dir_next === 4){
        next_row--;
     }

    already[curr_row][curr_col] = true;
    res.push(matrix[curr_row][curr_col]) 
    return SpiralOrderTravelsalDFS(matrix,already,row,col,next_row,next_col,dir_next,res);   
  }

}





function first_row(fixedrow, columstart, columend, matrix,res) {
    for (let i = columstart; i <= columend; i++) {
        res.push(matrix[fixedrow][i]);
    }
}

/* Reverse */
function last_row(fixedrow, columnstart, columnend, matrix,res) {
    for (let i = columnstart; i >= columnend; i--) {
        res.push(matrix[fixedrow][i]);
    }
}


function last_col(fixedcol, rowstart, rowend, matrix,res) {
    for (let i = rowstart; i <= rowend; i++) {
        res.push(matrix[i][fixedcol]);
    }
}

/* Reverse */
function first_col(fixedcol, rowstart, rowend, matrix,res) {
    for(let i = rowstart; i >= rowend; i--){
        res.push(matrix[i][fixedcol]);
    }
}

function SpiralOrderTravesal(row_start,row_end,column_start,column_end, matrix, res){
        if(row_start > row_end || column_start > column_end ){ // There isn't nothing to traversal
            return;
        }else{
            first_row(row_start, column_start, column_end, matrix,res);
            last_col(column_end,row_start+1,row_end-1,matrix,res);
            if(row_end > row_start )last_row(row_end,column_end,column_start,matrix,res);
            if(column_end > column_start)first_col(column_start,row_end-1,row_start+1,matrix,res); 
          return  SpiralOrderTravesal(row_start+1,row_end-1,column_start+1,column_end-1, matrix, res)
        }
}

function spiralOrder(matrix) {
    if(matrix.length === 0){
      return [];
    }
    let res = [];
    SpiralOrderTravesal(0,matrix.length-1,0,matrix[0].length-1,matrix,res)
    
    // If Matrix's square Matrix and impar add the central element
    /*
    if(matrix.length === matrix[0].length && matrix.length % 2 !== 0){
     let center = Math.floor(matrix.length / 2)   
     res.push(matrix[center][center])
    }
     */

    return res;
}





;
let matrix = [[1, 2, 3]];
let matrix1 = [[1],[2],[3]]
let matrix2 = [[1,2],[3,4]]
let matrix3 = [[1,2,3],[4,5,6],[7,8,9]]

//const res = spiralOrder(matrix3);
const res = spiralOrderDFS(matrix3)
console.log(res);

/* let matrix1 = [[1]];
let matri2x2 = [[1]]


let row_start = 0;
let row_end = 1;
let column_start = 0;
let column_end = 1;
right(row_start, column_start, column_end, matri2x2);
down(column_end,row_start,row_end,matri2x2);
left(row_end,column_end,column_start,matri2x2);
up(row_start,row_end,row_start,matri2x2);  */




