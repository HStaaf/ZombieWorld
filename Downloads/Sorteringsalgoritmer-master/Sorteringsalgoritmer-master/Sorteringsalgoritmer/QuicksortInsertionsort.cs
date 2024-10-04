public class QuicksortInsertionsort : IntSorter
{
    public int M = 0;
    InsertionSorter insertionSorter = new InsertionSorter();
    private string name = "QuicksortInsertionSort";
    public string Name => name;

    public void Sort(int[] a)
    {
        int N = a.Length;
        QuickSort(a, 0, N - 1);
    }

    private void QuickSort(int[] array, int lo, int hi)
    {
        while (lo < hi)
        {
            if (hi - lo < M)
            {
                insertionSorter.Sort(array,lo, hi);
                break;
            }

            int[] p = Partition(array, lo, hi);

            if (p[0] - lo < hi - p[1])
            {
                QuickSort(array, lo, p[0] - 1);
                lo = p[1] + 1;
            }
            else
            {
                QuickSort(array, p[1] + 1, hi);
                hi = p[0] - 1;
            }

        }


    }

    private int[] Partition(int[] array, int lo, int hi)
    {
        int pivotIndex = MedianOfThree(array, lo, hi);
        int pivotValue = array[pivotIndex];
        Swap(array, pivotIndex, hi);

        int lt = lo, gt = hi, i = lo;

        while (i <= gt)
        {
            if (array[i] < pivotValue)
            {
                Swap(array, lt++, i++);
            }
            else if (array[i] > pivotValue)
            {
                Swap(array, i, gt--);
            }
            else
            {
                i++;
            }
        }



        return new int[] { lt, gt };
    }

    private int MedianOfThree(int[] array, int lo, int hi)
    {
        int mid = (lo + hi) / 2;
        if (array[lo] > array[mid])
            Swap(array, lo, mid);
        if (array[lo] > array[hi])
            Swap(array, lo, hi);
        if (array[mid] > array[hi])
            Swap(array, mid, hi);
        return mid;
    }

    private void Swap(int[] array, int i, int j)
    {
        int temp = array[i];
        array[i] = array[j];
        array[j] = temp;
    }
}
