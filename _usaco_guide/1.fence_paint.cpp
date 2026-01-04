#include <fstream>
using namespace std;



int main() {
	
    ifstream fin("paint.in");
	ofstream fout("paint.out");
    int a, b, c, d;
	fin >> a >> b >> c >> d;

    if (a <= c && c <= b){
        fout << (max(b, d) - a);
        return 0;
    }else if ( c <= a && a <= d) {
        fout << (max(d, b) - c);
        return 0;
    }

    fout << (b  - a  + d - c);
    return 0;
}