#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void main()
{
    double Data[3];    // I'm interested in this information
    char junk1, junk2; // junk variables to avoid first two characters

    FILE * file = fopen("../../lib/create/cylinder.txt", "r"); // open file

    for(int i = 0; i < 2; i++) // each loop will read new line of file; i<3 for 3 lines in file
    {
        fscanf(file, "%*s %*s %lf\n", &Data[i]);; //store info in Data array
    }
    fclose(file);

    float max_height; // store data in respective variables
    float district_radius;

    max_height = Data[0];
    district_radius = Data[1];

    printf("Value of max_height is %f\n", max_height); // Print values to check
    printf("Value of distric_radius is %f\n", district_radius);
}