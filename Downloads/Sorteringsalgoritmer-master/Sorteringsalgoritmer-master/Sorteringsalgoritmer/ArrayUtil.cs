using System;
using System.Diagnostics;



public class ArrayUtil
{
    public delegate void SortDelegate(int[] array);

    public static void Shuffle(int[] a)
    {
        int N = a.Length;
        Random randomGenerator = new Random();
        for (int i = 0; i < N; i++)
        {
            int r = i + randomGenerator.Next(N - i);     
            int t = a[i]; a[i] = a[r]; a[r] = t;
        }
    }

    public static int[] CreateOrdered(int N)
    {
        int[] a = new int[N];
        Random randomGenerator = new Random();
        for (int i = 0, x = 0; i < N; i++)
        {
            x += randomGenerator.Next(5);
            a[i] = x;
        }
        return a;
    }

    public static int[] CreateShuffeled(int N)
    {
        int[] a = CreateOrdered(N);
        Shuffle(a);
        return a;
    }

    public class SortingException : Exception
    {
        public SortingException(String message) : base(message) { }
    }

    public static void TestOrdered(int[] a)
    {
        int N = a.Length;
        for (int i = 1; i < N; i++)
        {
            if (a[i] < a[i - 1])
            {
                throw new SortingException("Not sorted, a[" + (i - 1) + "] > a[" + i + "]");
            }
        }
    }

    public static int[] GenerateRandomArray(int size)
    {
        Random random = new Random();
        int[] array = new int[size];
        for (int i = 0; i < size; i++)
        {
            array[i] = random.Next(1, 1000); 
        }

        return array;
    }



    public static void MeasureSortTime<T>(int[] array, T sorter) where T : IntSorter
    {
        int[] arrayCopy = (int[])array.Clone();
        Stopwatch stopwatch = new Stopwatch();

        stopwatch.Start();
        sorter.Sort(arrayCopy);
        stopwatch.Stop();

        Console.WriteLine($"{array.Length} elements sorted in {stopwatch.ElapsedMilliseconds} ms using {sorter.Name}");
    }


    public static int[][] CreateArrayOfRandomArrays(params int[] sizes)
    {
        int[][] arrays = new int[sizes.Length][];

        if(sizes.Length == 0)
        {
            Console.WriteLine("Invalid input");
            return arrays;
        }

        for (int i = 0; i < sizes.Length; i++)
        {
            int size = sizes[i];
            int[] array = GenerateRandomArray(size);
            arrays[i] = array; 
        }

        return arrays;



    }


}
