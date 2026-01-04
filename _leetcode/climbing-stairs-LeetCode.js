/**
 * @param {number} n
 * @return {number}
 */

/**
 * 
 * O(1 using fibonacci formula)
 * https://math.hmc.edu/funfacts/fibonacci-number-formula/
 */
 var climbStairs = function(n) {
    let tabla = [0,1]

    for(let i = 2; i<=45; i++){
        tabla[i]= tabla[i-1] + tabla[i]
    }

    return tabla[n]
};