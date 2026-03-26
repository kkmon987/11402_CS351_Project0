#include <iostream>
#include <vector>
#include <unordered_map>
using namespace std;

int main()
{
    int count;
    cin >> count;

    vector<int> nums;
    for (int i = 0; i < count; i++)
    {
        int number;
        cin >> number;
        nums.push_back(number);
    }

    int target;
    cin >> target;

    unordered_map<int, int> mp; 

    for (int i = 0; i < nums.size(); i++)
    {
        int complement = target - nums[i];

        if (mp.find(complement) != mp.end())
        {
            cout << mp[complement] << " " << i << endl;
            return 0;
        }

        mp[nums[i]] = i;
    }
}