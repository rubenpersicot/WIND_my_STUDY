#include <stdio.h>
#include <malloc.h>
#include <stdlib.h>
#include <string.h>

#include <meshgems/meshgems.h>
#include <meshgems/meshgems_key_10977.h>

//char * get_key(const char filename[11], int number_of_vertices, int number_of_edges, int number_of_surface_elements, int number_of_volume_elements)
//{
//    char key_str[MESHGEMS_KEY_STR_LEN+1];
//    meshgems_compute_key_for_mesh(filename, number_of_vertices, number_of_edges, number_of_surface_elements, number_of_volume_elements, key_str);
//    printf(key_str);
//    char *new_key;
//    new_key=key_str;
//    return new_key;
//}

int write_key(const char filename[29], int number_of_vertices, int number_of_edges, int number_of_surface_elements, int number_of_volume_elements)
{
   int num;
   FILE *fptr;

   char key_str[MESHGEMS_KEY_STR_LEN+1];
   meshgems_compute_key_for_mesh(filename, number_of_vertices, number_of_edges, number_of_surface_elements, number_of_volume_elements, key_str);

   fptr = fopen("key.txt","w");
   fprintf(fptr,"%s", key_str);
   fclose(fptr);

   return 0;
}
