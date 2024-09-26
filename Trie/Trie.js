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
                return false;
            } else {
                node = node.keys.get(prefix[index]);
            };
            index++
        };
        return true;
    };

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


const myTrie = new Trie()
myTrie.add('ball'); 
myTrie.add('bat'); 
myTrie.add('doll'); 
myTrie.add('dork'); 
myTrie.add('do'); 
myTrie.add('dorm')
myTrie.add('send')
myTrie.add('sense')
console.log(myTrie.isWord('doll'))
console.log(myTrie.isWord('dor'))
console.log(myTrie.isWord('dorf'))
console.log(myTrie.print())