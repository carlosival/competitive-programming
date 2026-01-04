/**
 * @param {string} word
 * @return {boolean}
 */
var detectCapitalUse = function(word) {
    if(word[0] === word[0].toLowerCase()){
        return word.every( letter => letter === letter.toLowerCase())
    }
    let eliminado = [...word]
    eliminado.shift();

    return eliminado.every( letter => letter === letter.toLowerCase()) || eliminado.every( letter => letter === letter.toUpperCase());
};

const word = "Uaa";
const res = detectCapitalUse(word)
console.log(res)