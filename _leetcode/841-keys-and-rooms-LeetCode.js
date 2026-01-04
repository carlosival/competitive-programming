/**
 * @param {number[][]} rooms
 * @return {boolean}
 */
var canVisitAllRooms1 = function(rooms) {
    const already = new Set()
    const process = [0]
    let key = null
    
    while(process.length > 0){
        key = process.shift()
        already.add(key)
        let keys = rooms[key]
        for(let key of keys){
          if(!already.has(key)) process.push(key)
        }
        
    }

  return  already.size === rooms.length 
};

var canVisitAllRooms = function(rooms) {
    const already = new Set()
    const keys = [0]
    dfs(0,keys,rooms,already)

  return  already.size === rooms.length 
};

function dfs(currentKey,keys,rooms,already){
     // There is nothing more to process
    if(currentKey >= keys.length) return;
    
    // Add current key to already process key
    already.add(keys[currentKey])

    // add other keys to process 
    for(let key of rooms[keys[currentKey]]){
        if(!already.has(key)) keys.push(key)
    }

    // call the function with the next element to process
    dfs(++currentKey,keys,rooms,already)
}

const rooms = [[1,3],[3,0,1],[2],[0]]

const res = canVisitAllRooms(rooms)