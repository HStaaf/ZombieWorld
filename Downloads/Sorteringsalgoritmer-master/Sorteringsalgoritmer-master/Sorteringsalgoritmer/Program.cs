using System;
using System.Linq;
using static System.Runtime.InteropServices.JavaScript.JSType;

namespace Sorteringsalgoritmer
{
    internal class Program
    {
        static void Main(string[] args)
        {
            Mergesort mergeSorter = new Mergesort();
            Quicksort quickSorter = new Quicksort();
            QuicksortInsertionsort quickSortInsertionSorter = new QuicksortInsertionsort();
            MergesortInsertionsort mergesortInsertionsorter = new MergesortInsertionsort();
            
            string? execise = Console.ReadLine();
            Console.WriteLine("----------------------");

            switch (execise)
            {
                case "1a":
                    Exercise1a();
                    break;
                case "1b":
                    Exercise1b();
                    break;
                case "2b":
                    Exercise2b();
                    break;
                default:
                    Console.WriteLine("Invalid input");
                    break;
            }

            void Exercise1a()
            {
                int[] array = { 38, 27, 43, 3, 9, 82, 10 };

                Console.WriteLine("Original array: " + string.Join(", ", array));

                mergeSorter.Sort(array);
                Console.WriteLine("Sorted array with Mergesort: " + string.Join(", ", array));

                ArrayUtil.Shuffle(array);
                Console.WriteLine("Shuffled array: " + string.Join(", ", array));

                quickSorter.Sort(array);
                Console.WriteLine("Sorted array with Quicksort: " + string.Join(", ", array));
            }
            
            void Exercise1b()
            {
                Console.WriteLine("Creating random arrays");
                int[][] intArrays = ArrayUtil.CreateArrayOfRandomArrays(20000, 40000, 80000, 160000, 400000, 750000, 1500000, 2000000, 3000000, 10000000);

                foreach (int[] array in intArrays)
                {
                    ArrayUtil.MeasureSortTime(array, mergeSorter);
                }
                Console.WriteLine("-------------------------------------");
                foreach (int[] array in intArrays)
                {
                    ArrayUtil.MeasureSortTime(array, quickSorter);
                }
            }

            void Exercise2b()
            {
                Console.WriteLine("Creating random arrays");
                int[][] intArrays = ArrayUtil.CreateArrayOfRandomArrays(50000000);


                int[] Mvals = { 15, 30, 40, 60, 80, 100 };
                foreach (int[] array in intArrays)
                {
                    foreach (int M in Mvals)
                    {
                        quickSortInsertionSorter.M = M;
                        ArrayUtil.MeasureSortTime(array, mergesortInsertionsorter);
                    }
                }


            }


           

        }
    }
}
