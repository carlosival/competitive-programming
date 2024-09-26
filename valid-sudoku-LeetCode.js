/**
 * @param {character[][]} board
 * @return {boolean}
 */
var isValidSudoku = function(board) {
    
    const rowHashSet= new Map(Array.from({length: 9}, (x, i) => [i,new Set()]));
    const colHashSet= new Map(Array.from({length: 9}, (x, i) => [i,new Set()]));
    const regionHashSet = new Map();

for(let row=0; row<3; row++){
  for(let col=0; col<3; col++){
    regionHashSet.set(row.toString()+col.toString(),new Set())
  }
}

for(let row = 0; row < 9; row++){
    for(let col = 0; col < 9; col++){
        if( board[row][col] !== '.'){
        let region = `${Math.floor(row/3)}` +`${Math.floor(col/3)}`
        if( rowHashSet.get(row).has(board[row][col]) || 
            colHashSet.get(col).has(board[row][col]) || 
            regionHashSet.get(region).has(board[row][col])){
            return false
        }
         rowHashSet.get(row).add(board[row][col])
         colHashSet.get(col).add(board[row][col])
         regionHashSet.get(region).add(board[row][col])


        }    
    }
}

 return true;
};

const board1 = 
[["5","3",".",".","7",".",".",".","."]
,["6",".",".","1","9","5",".",".","."]
,[".","9","8",".",".",".",".","6","."]
,["8",".",".",".","6",".",".",".","3"]
,["4",".",".","8",".","3",".",".","1"]
,["7",".",".",".","2",".",".",".","6"]
,[".","6",".",".",".",".","2","8","."]
,[".",".",".","4","1","9",".",".","5"]
,[".",".",".",".","8",".",".","7","9"]]


const board2 = 
[["8","3",".",".","7",".",".",".","."]
,["6",".",".","1","9","5",".",".","."]
,[".","9","8",".",".",".",".","6","."]
,["8",".",".",".","6",".",".",".","3"]
,["4",".",".","8",".","3",".",".","1"]
,["7",".",".",".","2",".",".",".","6"]
,[".","6",".",".",".",".","2","8","."]
,[".",".",".","4","1","9",".",".","5"]
,[".",".",".",".","8",".",".","7","9"]]


const res = isValidSudoku(board1)

console.log(res)