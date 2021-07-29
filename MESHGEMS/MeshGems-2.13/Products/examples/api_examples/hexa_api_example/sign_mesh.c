#include <stdio.h>
#include <malloc.h>
#include <stdlib.h>
#include <string.h>

#include <meshgems/meshgems.h>
#include <meshgems/meshgems_key_10977.h>

int number_of_vertices=1877;
int number_of_edges=180;
int number_of_surface_elements=2526;
int number_of_volume_elements=7135;
const char filename[11]="Mesh_1.mesh";

char key_str[MESHGEMS_KEY_STR_LEN+1];





int main()
{
meshgems_compute_key_for_mesh(filename,
        number_of_vertices, number_of_edges,
        number_of_surface_elements, number_of_volume_elements,
        key_str);
        
printf(key_str);
printf("\n");
 
    return 0;
}
