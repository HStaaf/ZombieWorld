public class MergesortInsertionsort : IntSorter
{
    public int M = 0;
    InsertionSorter insertionSorter = new InsertionSorter();
    private string name = "MergesortInsertionSort";
    public string Name => name;

    public void Sort(int[] a)
    {
        int N = a.Length;
        MergeSort(a, 0, N - 1);
    }

    private void MergeSort(int[] array, int lo, int hi)
    {
        if (lo < hi)
        {
            if (hi - lo < M)
            {
                insertionSorter.Sort(array, lo, hi);
                return;
            }

            int mid = (lo + hi) / 2;

            MergeSort(array, lo, mid);
            MergeSort(array, mid + 1, hi);

            Merge(array, lo, mid, hi);
        }
    }

    private void Merge(int[] array, int lo, int mid, int hi)
    {
        int n1 = mid - lo + 1;
        int n2 = hi - mid;

        int[] leftArray = new int[n1];
        int[] rightArray = new int[n2];

        Array.Copy(array, lo, leftArray, 0, n1);
        Array.Copy(array, mid + 1, rightArray, 0, n2);

        int i = 0, j = 0, k = lo;

        while (i < n1 && j < n2)
        {
            if (leftArray[i] <= rightArray[j])
            {
                array[k] = leftArray[i];
                i++;
            }
            else
            {
                array[k] = rightArray[j];
                j++;
            }
            k++;
        }

        while (i < n1)
        {
            array[k] = leftArray[i];
            i++;
            k++;
        }

        while (j < n2)
        {
            array[k] = rightArray[j];
            j++;
            k++;
        }
    }
}