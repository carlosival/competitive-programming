/**
 * @param {number[][]} grid
 * @return {number}
 */
var orangesRotting = function(grid) {
    const rottens = []
    setInitRottens(grid, rottens)
    let min = 0;
    while(rottens.length > 0){
    let length = rottens.length
    for (let i = 0; i < length; i++) {
        let pos = rottens.shift()
        // add New Neighbors to analize
        addNeighboards(pos, grid, rottens);
    }
    if(rottens.length > 0) min++
    }

    // Analize if all rotten return minutes or -1
    if(isAllRottenOrEmpty(grid)) return min

    return -1
};

function isAllRottenOrEmpty(grid){
    for (const row of grid) {
        for (let col of row) {
            if(col === 1){
               return false
            }      
        }     
    }

    return true
}

function setInitRottens(grid, rottens){
  for(let i = 0; i < grid.length; i++){

     for(let j = 0; j < grid[i].length ;j++){
         if(grid[i][j] === 2) rottens.push([i,j])
     }
  }
}

function addNeighboards(pos, maze, rottens) {

    const up = [pos[0] - 1, pos[1]]
    const down = [pos[0] + 1, pos[1]]
    const right = [pos[0], pos[1] + 1]
    const left = [pos[0], pos[1] - 1]

    if (!outBounds(up, maze) && !isEmpty(up, maze) && !isRotten(up, maze)) {
        setRotten(up, maze)
        rottens.push(up);
    }

    if (!outBounds(down, maze) && !isEmpty(down, maze) && !isRotten(down, maze)) {
        setRotten(down, maze)
        rottens.push(down);
    }

    if (!outBounds(right, maze) && !isEmpty(right, maze) && !isRotten(right, maze)) {
        setRotten(right, maze)
        rottens.push(right);
    }

    if (!outBounds(left, maze) && !isEmpty(left, maze) && !isRotten(left, maze)) {
        setRotten(left, maze)
        rottens.push(left);
    }

}

function outBounds(pos, maze) {
    const rowLength = maze.length - 1
    const colLength = maze[0].length - 1

    return !(pos[0] >= 0 && pos[0] <= rowLength && pos[1] >= 0 && pos[1] <= colLength)
}

function isRotten(pos,grid){
 return grid[pos[0]][pos[1]] === 2
}

function isEmpty(pos,grid){
    return grid[pos[0]][pos[1]] === 0
}

function setRotten(pos,grid){
    grid[pos[0]][pos[1]] = 2
}

const grid1 = [[2,1,1],[1,1,0],[0,1,1]]
const res1 = orangesRotting(grid1)
const grid2 = [[2,1,1],[0,1,1],[1,0,1]]
const res2 = orangesRotting(grid2)
const grid3 = [[0,2]]
const res3 = orangesRotting(grid3)
console.log(res1)
console.log(res2)
console.log(res3)