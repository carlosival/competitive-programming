/* Trie Data Structure */

class Node {
    constructor() {
        this.keys = new Map();
        this.end = false;
    }

    setEnd() {
        this.end = true;
    };
    isEnd() {
        return this.end;
    };
}

class Trie {
    constructor() {
        this.root = new Node();
    }
    add(word) {
        
        let currNode = this.root;
        for(const letter of word){
            if (!currNode.keys.has(letter)) {
                currNode.keys.set(letter, new Node());
            }
            currNode = currNode.keys.get(letter)
        }

        currNode.setEnd()
    
    };

    isWord(word) {
        let node = this.root;
        let index = 0;
        while (index < word.length) {
            if (!node.keys.has(word[index])) {
                return false;
            } else {
                node = node.keys.get(word[index]);
            };
            index++
        };
        return node.isEnd()
    };

    startsWith(prefix) {
        let node = this.root;
        let index = 0;
        while (index < prefix.length) {
            if (!node.keys.has(prefix[index])) {
                return null;
            } else {
                node = node.keys.get(prefix[index]);
            };
            index++
        };
        return node;
    };

    search(node,string,words){
        if(words.length >=3){
            return;
        }

        if(node.keys.size != 0){
            if (node.isEnd() && words.length <= 3) {
                words.push(string);
            };
            for (let letter of node.keys.keys()) {
                this.search(node.keys.get(letter), string.concat(letter), words);
            };
            
        }else{
           if(words.length <= 3) words.push(string)
        }

    }


    print() {
        let words = new Array();
        let search = function (node, string) {
            if (node.keys.size != 0) {
                for (let letter of node.keys.keys()) {
                    search(node.keys.get(letter), string.concat(letter));
                };
                if (node.isEnd()) {
                    words.push(string);
                };
            } else {
                string.length > 0 ? words.push(string) : undefined;
                return;
            };
        };
        search(this.root, new String());
        return words.length > 0 ? words : mo;
    };
}


/**
 * @param {string[]} products
 * @param {string} searchWord
 * @return {string[][]}
 */
var suggestedProducts = function(products, searchWord) {
    const suggest = []
    const myTrie = new Trie()
    products.sort()
    
    for(const prod of products){
        myTrie.add(prod)
    }

    let prefix = '';
    let node = null
    for(const letter of searchWord){
        let words = new Array()
        prefix = prefix.concat(letter)
        node = myTrie.startsWith(prefix)
        if(node){
         myTrie.search(node,prefix,words)
        }
        
        suggest.push(words)
    

    }
    return suggest
};



const products = ["mobile","mouse","moneypot","monitor","mousepad"]; 
const searchWord = "havana"
const res = suggestedProducts(products,searchWord)