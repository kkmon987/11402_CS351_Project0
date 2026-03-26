#include <iostream>
#include <vector>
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

    for (int i = 0; i < nums.size(); i++)
    {
        for (int j = i + 1; j < nums.size(); j++)
        {
            if (nums[i] + nums[j] == target)
            {
                cout << i << " " << j << endl;
                return 0;
            }
        }
    }

    return 0;
}