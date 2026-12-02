#include<iostream>
#include<fstream>
#include<vector>
#include<string>
#include<unordered_map>

using namespace std;

int main() {
	ifstream input("input.txt");
	int line, t1=0, t2=0, t3=0, l1=-1, l2=-1, l3=-1;
	vector<int> ids;
	unordered_map<int, int> counts;

	counts[-1] = 10;

	while (input >> line) ids.push_back(line);
	input.close();

	for (int id : ids) counts[id]++;

	for (auto count : counts) {
		if (count.first == -1 || count.first == 0) continue;
		if (count.second > counts[t1]) {
			t3 = t2;
			t2 = t1;
			t1 = count.first;
		}
		else if (count.second > counts[t2]) {
			t3 = t2;
			t2 = count.first;
		}
		else if (count.second > counts[t3]) {
			t3 = count.first;
		}

		if (count.second < counts[l1]) {
			l3 = l2;
			l2 = l1;
			l1 = count.first;
		}
		else if (count.second < counts[l2]) {
			l3 = l2;
			l2 = count.first;
		}
		else if (count.second < counts[l3]) {
			l3 = count.first;
		}
	}

	cout << t1*t2*t3 << endl << l1*l2*l3 << endl;

	return 0;
}
