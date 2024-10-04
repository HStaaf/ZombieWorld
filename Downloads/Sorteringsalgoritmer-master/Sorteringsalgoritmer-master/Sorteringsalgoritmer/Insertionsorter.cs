using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

public class InsertionSorter : IntSorter
{
    private string name = "IntSorter";
    public string Name => name;

    public void Sort(int[] a)
    {
        int N = a.Length;
        for (int i = 0; i < N; i++)
        {
            for (int j = i; j > 0 && a[j] < a[j - 1]; j--)
            {
                int x = a[j]; a[j] = a[j - 1]; a[j - 1] = x;
            }
        }
    }

    public void Sort(int[] array, int lo, int hi)
    {
        for (int i = lo + 1; i <= hi; i++)
        {
            int key = array[i];
            int j = i - 1;

            while (j >= lo && array[j] > key)
            {
                array[j + 1] = array[j];
                j--;
            }
            array[j + 1] = key;
        }
    }
}

