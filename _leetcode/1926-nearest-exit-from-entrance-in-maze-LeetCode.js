var nearestExit = function (maze, entrance) {

    const neighbors = []
    setVisited(entrance, maze)
    addNeighboards(entrance, maze, neighbors);
    let count = 1;
    while(neighbors.length > 0){
    let length = neighbors.length
    for (let i = 0; i < length; i++) {
        let pos = neighbors.shift()
        if (isExit(pos, maze)) {
            return count
        }
        // add New Neighbors to analize
        addNeighboards(pos, maze, neighbors);
    }
    count++
    }

    return -1
};




/**
 * @param {character[][]} maze
 * @param {number[]} entrance
 * @return {number}
 */
var nearestExitRecursive = function (maze, entrance) {

    const neighbors = []
    setVisited(entrance, maze)
    addNeighboards(entrance, maze, neighbors);
    return pathFinder(maze, neighbors, 1)
};

function addNeighboards(pos, maze, neighbors) {

    const up = [pos[0] - 1, pos[1]]
    const down = [pos[0] + 1, pos[1]]
    const right = [pos[0], pos[1] + 1]
    const left = [pos[0], pos[1] - 1]

    if (!outBounds(up, maze) && !isVisited(up, maze) && !isWall(up, maze)) {
        setVisited(up, maze)
        neighbors.push(up);
    }

    if (!outBounds(down, maze) && !isVisited(down, maze) && !isWall(down, maze)) {
        setVisited(down, maze)
        neighbors.push(down);
    }

    if (!outBounds(right, maze) && !isVisited(right, maze) && !isWall(right, maze)) {
        setVisited(right, maze)
        neighbors.push(right);
    }

    if (!outBounds(left, maze) && !isVisited(left, maze) && !isWall(left, maze)) {
        setVisited(left, maze)
        neighbors.push(left);
    }

}

/**
 * @param {number[]} pos
 * @param {character[][]} maze
 */
function isExit(pos, maze) {
    const rowLength = maze.length - 1
    const colLength = maze[0].length - 1

    return pos[0] === 0 || pos[1] === 0 || pos[0] === rowLength || pos[1] === colLength

}

function outBounds(pos, maze) {
    const rowLength = maze.length - 1
    const colLength = maze[0].length - 1

    return !(pos[0] >= 0 && pos[0] <= rowLength && pos[1] >= 0 && pos[1] <= colLength)
}

/**
 * @param {number[]} pos
 * @param {character[][]} maze
 */
function isWall(pos, maze) {
    return maze[pos[0]][pos[1]] === '+'
}

function setVisited(pos, maze) {
    maze[pos[0]][pos[1]] = '*'
}

function isVisited(pos, maze) {
    return maze[pos[0]][pos[1]] === '*'
}


function pathFinder(maze, neighbors, count) {

    if (neighbors.length === 0) {
        return -1;
    }
    const length = neighbors.length
    for (let i = 0; i < length; i++) {
        let pos = neighbors.shift()
        if (isExit(pos, maze)) {
            return count
        }

        // add New Neighbors to analize
        addNeighboards(pos, maze, neighbors);
    }
    return pathFinder(maze, neighbors, count + 1)
}



const maze =
    [["+", ".", "+", "+", "+", "+", "+"], ["+", ".", "+", ".", ".", ".", "+"], ["+", ".", "+", ".", "+", ".", "+"], ["+", ".", ".", ".", "+", ".", "+"], ["+", "+", "+", "+", "+", ".", "+"]]

const entrance = [0, 1]

const res = nearestExit(maze, entrance)

console.log(res)
