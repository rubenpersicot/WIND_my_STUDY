/*============================================================================
 * Definition of the calculation mesh.
 *
 * Mesh modification function examples.
 *============================================================================*/

/* code_saturne version 7.1-alpha */

/*
  This file is part of Code_Saturne, a general-purpose CFD tool.
  Copyright (C) 1998-2021 EDF S.A.
  This program is free software; you can redistribute it and/or modify it under
  the terms of the GNU General Public License as published by the Free Software
  Foundation; either version 2 of the License, or (at your option) any later
  version.
  This program is distributed in the hope that it will be useful, but WITHOUT
  ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
  FOR A PARTICULAR PURPOSE.  See the GNU General Public License for more
  details.
  You should have received a copy of the GNU General Public License along with
  this program; if not, write to the Free Software Foundation, Inc., 51 Franklin
  Street, Fifth Floor, Boston, MA 02110-1301, USA.
*/

/*----------------------------------------------------------------------------*/

#include "cs_defs.h"

/*----------------------------------------------------------------------------
 * Standard C library headers
 *----------------------------------------------------------------------------*/

#include <assert.h>
#include <math.h>
#include <stdarg.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <sys/stat.h>

/*----------------------------------------------------------------------------
 * Local headers
 *----------------------------------------------------------------------------*/

#include "cs_headers.h"
#include "bft_printf.h"

/*----------------------------------------------------------------------------*/

BEGIN_C_DECLS

void
cs_user_mesh_modify(cs_mesh_t  *mesh)
{
/*----------------------------------------------------------------------------
  GROUND
 *----------------------------------------------------------------------------*/
{
    cs_lnum_t   n_selected_faces = 0;
    cs_lnum_t  *selected_faces = NULL;

    const char criteria[] = "all[]";

    BFT_MALLOC(selected_faces, mesh->n_b_faces, cs_lnum_t);
    cs_selector_get_b_face_list(criteria,
                                &n_selected_faces,
                                selected_faces);

    cs_lnum_t   n_selected_elts = 0;
    cs_lnum_t  *selected_futuresol_temp = NULL;
    cs_lnum_t  *selected_futuresol = NULL;
    cs_lnum_t   n_selected_futuresol = 0;

    BFT_MALLOC(selected_futuresol_temp, mesh->n_b_faces, cs_lnum_t);
    for (cs_lnum_t face_id = 0; face_id < mesh->n_b_faces; face_id++){
      selected_futuresol_temp[face_id]=0;
    }

    cs_mesh_quantities_t *mq = cs_mesh_quantities_create();
    // First : compute temporary mesh_quantities
    // Careful:  needs to be freed at the end of the file
    cs_mesh_quantities_compute_preprocess(mesh,mq);

    // Get meshquantities needed for the iterative process
    const cs_real_3_t *restrict b_face_cog= (const cs_real_3_t *restrict)mq->b_face_cog;
    const cs_real_3_t *restrict b_face_normal= (const cs_real_3_t *restrict)mq->b_face_normal;
    for (cs_lnum_t face_id= 0; face_id < n_selected_faces; face_id++){
      cs_lnum_t selected_face = selected_faces[face_id];
      cs_real_3_t normale;
      cs_math_3_normalize(b_face_normal[selected_face],normale);
      if(fabs(normale[2])>0.5 && b_face_cog[selected_face][2]<0.1 ){
        selected_futuresol_temp[selected_face] = 1;
        n_selected_futuresol++;
      }
    }

    BFT_MALLOC(selected_futuresol, n_selected_futuresol , cs_lnum_t);
    n_selected_futuresol = 0;

    for (cs_lnum_t face_id = 0; face_id < mesh->n_b_faces; face_id++){
      if (selected_futuresol_temp[face_id]>0.5){
        selected_futuresol[n_selected_futuresol]=face_id;
        n_selected_futuresol++;
      }
    }
    cs_mesh_group_b_faces_add(mesh,
                              "GROUND",
                              n_selected_futuresol,
                              selected_futuresol);
    BFT_FREE(selected_faces);
    BFT_FREE(selected_futuresol_temp);
    BFT_FREE(selected_futuresol);

    /* Mark mesh as modified to save it */

    mesh->modified |= CS_MESH_MODIFIED;
  }
/*----------------------------------------------------------------------------
  TOP
 *----------------------------------------------------------------------------*/
{
    /* Collect study domain data */
    double Data[5];    // I'm interested in this information
    FILE *file = fopen("cylinder.txt", "r"); // open file
    for(int i = 0; i < 5; i++) // each loop will read new line of file; i<3 for 3 lines in file
    {
        fscanf(file, "%*s %*s %lf", &Data[i]); //store info in Data array
    }
    fclose(file);
    float max_height; // store data in respective variables
    float star_height;
    float cylinder_height;
    float district_radius;
    float salome_radius;
    max_height = Data[0];
    star_height = Data[1];
    cylinder_height = Data[2];
    district_radius = Data[3];
    salome_radius = Data[4];

    cs_lnum_t   n_selected_faces = 0;
    cs_lnum_t  *selected_faces = NULL;

    const char criteria[] = "all[]";

    BFT_MALLOC(selected_faces, mesh->n_b_faces, cs_lnum_t);
    cs_selector_get_b_face_list(criteria,
                                &n_selected_faces,
                                selected_faces);

    cs_lnum_t   n_selected_elts = 0;
    cs_lnum_t  *selected_futuresol_temp = NULL;
    cs_lnum_t  *selected_futuresol = NULL;
    cs_lnum_t   n_selected_futuresol = 0;
    cs_real_t rayon_cible = district_radius + max_height;

    BFT_MALLOC(selected_futuresol_temp, mesh->n_b_faces, cs_lnum_t);
    for (cs_lnum_t face_id = 0; face_id < mesh->n_b_faces; face_id++){
      selected_futuresol_temp[face_id]=0;
    }

    cs_mesh_quantities_t *mq = cs_mesh_quantities_create();
    // First : compute temporary mesh_quantities
    // Careful:  needs to be freed at the end of the file
    cs_mesh_quantities_compute_preprocess(mesh,mq);

    // Get meshquantities needed for the iterative process
    const cs_real_3_t *restrict b_face_cog= (const cs_real_3_t *restrict)mq->b_face_cog;
    const cs_real_3_t *restrict b_face_normal= (const cs_real_3_t *restrict)mq->b_face_normal;
    for (cs_lnum_t face_id= 0; face_id < n_selected_faces; face_id++){
      cs_lnum_t selected_face = selected_faces[face_id];
      cs_real_3_t normale;
      cs_math_3_normalize(b_face_normal[selected_face],normale);
      if(fabs(normale[2])>0.5 && b_face_cog[selected_face][2]>2*max_height ){
        selected_futuresol_temp[selected_face] = 1;
        n_selected_futuresol++;
      }
    }

    BFT_MALLOC(selected_futuresol, n_selected_futuresol , cs_lnum_t);
    n_selected_futuresol = 0;

    for (cs_lnum_t face_id = 0; face_id < mesh->n_b_faces; face_id++){
      if (selected_futuresol_temp[face_id]>0.5){
        selected_futuresol[n_selected_futuresol]=face_id;
        n_selected_futuresol++;
      }
    }
    cs_mesh_group_b_faces_add(mesh,
                              "TOP",
                              n_selected_futuresol,
                              selected_futuresol);
    BFT_FREE(selected_faces);
    BFT_FREE(selected_futuresol_temp);
    BFT_FREE(selected_futuresol);

    /* Mark mesh as modified to save it */

    mesh->modified |= CS_MESH_MODIFIED;
  }
/*----------------------------------------------------------------------------
  IO
 *----------------------------------------------------------------------------*/
  {
    /* Collect study domain data */
    double Data[5];    // I'm interested in this information
    FILE *file = fopen("cylinder.txt", "r"); // open file
    for(int i = 0; i < 5; i++) // each loop will read new line of file; i<3 for 3 lines in file
    {
        fscanf(file, "%*s %*s %lf", &Data[i]); //store info in Data array
    }
    fclose(file);
    float max_height; // store data in respective variables
    float star_height;
    float cylinder_height;
    float district_radius;
    float salome_radius;
    max_height = Data[0];
    star_height = Data[1];
    cylinder_height = Data[2];
    district_radius = Data[3];
    salome_radius = Data[4];

    cs_lnum_t   n_selected_faces = 0;
    cs_lnum_t  *selected_faces = NULL;

    const char criteria[] = "all[]";

    BFT_MALLOC(selected_faces, mesh->n_b_faces, cs_lnum_t);
    cs_selector_get_b_face_list(criteria,
                                &n_selected_faces,
                                selected_faces);

    cs_lnum_t   n_selected_elts = 0;
    cs_lnum_t  *selected_futuresol_temp = NULL;
    cs_lnum_t  *selected_futuresol = NULL;
    cs_lnum_t   n_selected_futuresol = 0;
    cs_real_t rayon_cible = district_radius + max_height;

    BFT_MALLOC(selected_futuresol_temp, mesh->n_b_faces, cs_lnum_t);
    for (cs_lnum_t face_id = 0; face_id < mesh->n_b_faces; face_id++){
      selected_futuresol_temp[face_id]=0;
    }

    cs_mesh_quantities_t *mq = cs_mesh_quantities_create();
    // First : compute temporary mesh_quantities
    // Careful:  needs to be freed at the end of the file
    cs_mesh_quantities_compute_preprocess(mesh,mq);

    // Get meshquantities needed for the iterative process
    const cs_real_3_t *restrict b_face_cog= (const cs_real_3_t *restrict)mq->b_face_cog;
    const cs_real_3_t *restrict b_face_normal= (const cs_real_3_t *restrict)mq->b_face_normal;
    for (cs_lnum_t face_id= 0; face_id < n_selected_faces; face_id++){
      cs_lnum_t selected_face = selected_faces[face_id];
      cs_real_3_t normale;
      cs_math_3_normalize(b_face_normal[selected_face],normale);
      if(fabs(normale[2])<0.5 && sqrt(cs_math_pow2(b_face_cog[selected_face][0])+cs_math_pow2(b_face_cog[selected_face][1]))<salome_radius+100
      && sqrt(cs_math_pow2(b_face_cog[selected_face][0])+cs_math_pow2(b_face_cog[selected_face][1]))>salome_radius-100){
        selected_futuresol_temp[selected_face] = 1;
        n_selected_futuresol++;
      }
    }

    BFT_MALLOC(selected_futuresol, n_selected_futuresol , cs_lnum_t);
    n_selected_futuresol = 0;

    for (cs_lnum_t face_id = 0; face_id < mesh->n_b_faces; face_id++){
      if (selected_futuresol_temp[face_id]>0.5){
        selected_futuresol[n_selected_futuresol]=face_id;
        n_selected_futuresol++;
      }
    }
    cs_mesh_group_b_faces_add(mesh,
                              "IO",
                              n_selected_futuresol,
                              selected_futuresol);
    BFT_FREE(selected_faces);
    BFT_FREE(selected_futuresol_temp);
    BFT_FREE(selected_futuresol);

    /* Mark mesh as modified to save it */

    mesh->modified |= CS_MESH_MODIFIED;
  }
/*----------------------------------------------------------------------------
 * Extrusion on the face IO
 *----------------------------------------------------------------------------*/
{
    /* Collect study domain data */
    double Data[5];    // I'm interested in this information
    FILE *file = fopen("cylinder.txt", "r"); // open file
    for(int i = 0; i < 5; i++) // each loop will read new line of file; i<3 for 3 lines in file
    {
        fscanf(file, "%*s %*s %lf", &Data[i]); //store info in Data array
    }
    fclose(file);
    float max_height; // store data in respective variables
    float star_height;
    float cylinder_height;
    float district_radius;
    float salome_radius;
    max_height = Data[0];
    star_height = Data[1];
    cylinder_height = Data[2];
    district_radius = Data[3];
    salome_radius = Data[4];

    int n_zones = 1;
    const char *sel_criteria[] = {"IO"};
    const float zone_expansion[] = {1.2};
    cs_mesh_extrude_face_info_t *efi = cs_mesh_extrude_face_info_create(mesh);

    cs_lnum_t n_faces;
    cs_lnum_t *face_list;
    cs_lnum_t *vtx_ids;
    cs_real_t x_centre=0.0;
    cs_real_t y_centre=0.0;

    cs_real_t final_r = (8*star_height+district_radius)/salome_radius;

    if ((8*star_height+district_radius)/salome_radius < (5*max_height + district_radius)/salome_radius) {
        final_r = (5*max_height+district_radius)/salome_radius;
    }

    bft_printf("final_r = %f\n",final_r);

//    else {
//        cs_real_t final_r = (15*star_height+district_radius)/salome_radius;
//    }

//    cs_real_t final_r =(15*max_height+district_radius)/salome_radius;

    const int zone_layers[] = {10};
    const double zone_thickness[] = {1};

    BFT_MALLOC(face_list, mesh->n_b_faces, cs_lnum_t);
    BFT_MALLOC(vtx_ids, mesh->n_vertices, cs_lnum_t);

    for (int z_id = 0; z_id < n_zones; z_id++) {

      cs_selector_get_b_face_list(sel_criteria[z_id], &n_faces, face_list);

      cs_mesh_extrude_set_info_by_zone(efi,
                                       zone_layers[z_id],
                                       zone_thickness[z_id],
                                       zone_expansion[z_id],
                                       n_faces,
                                       face_list);

    }

    BFT_FREE(face_list);
    BFT_MALLOC(face_list, mesh->n_b_faces, cs_lnum_t);


    /* Determine vertex values for extrusion */

    cs_mesh_extrude_vectors_t *e = cs_mesh_extrude_vectors_create(efi);

    /* Overwrite the total coord_shift */
    cs_real_3_t *vtx_coords = (cs_real_3_t *)mesh->vtx_coord;

    for (cs_lnum_t id = 0; id < e->n_vertices; id++) {
      cs_lnum_t v_id = e->vertex_ids[id];
      e->coord_shift[id][0] = (final_r)*(vtx_coords[v_id][0]-x_centre);
      e->coord_shift[id][1] = (final_r)*(vtx_coords[v_id][1]-y_centre);
      e->coord_shift[id][2] = 0;
      /* Percentage of the original z coordinate */
    }

    /* Extrude mesh with this */

    cs_mesh_extrude_face_info_destroy(&efi);

    cs_mesh_extrude(mesh,
                    e,
                    false); /* Maintain group classes of interior
                              faces previously on boundary */

    cs_mesh_extrude_vectors_destroy(&e);

  }
/*----------------------------------------------------------------------------
 * Add boundary layers on GROUND 
 *----------------------------------------------------------------------------*/
//  {
//    /* Define extrusion parameters for each face */
//
//    int n_zones = 2;
//    const char *sel_criteria[] = {"GROUND"};
//    const int zone_layers[] = {5};
//    const double zone_thickness[] = {1};
//    const float zone_expansion[] = {1};
//
//    cs_mesh_extrude_face_info_t *efi = cs_mesh_extrude_face_info_create(mesh);
//
//    cs_lnum_t n_faces;
//    cs_lnum_t *face_list;
//
//    BFT_MALLOC(face_list, mesh->n_b_faces, cs_lnum_t);
//
//    for (int z_id = 0; z_id < n_zones; z_id++) {
//
//      cs_selector_get_b_face_list(sel_criteria[z_id], &n_faces, face_list);
//
//      cs_mesh_extrude_set_info_by_zone(efi,
//                                       zone_layers[z_id],
//                                       zone_thickness[z_id],
//                                       zone_expansion[z_id],
//                                       n_faces,
//                                       face_list);
//
//    }
//
//    BFT_FREE(face_list);
//
//    /* Determine vertex values for extrusion */
//
//    cs_mesh_extrude_vectors_t *e = cs_mesh_extrude_vectors_create(efi);
//
//    /* Overwrite the total coord_shift */
//    cs_real_3_t *vtx_coords = (cs_real_3_t *)mesh->vtx_coord;
//
//    for (cs_lnum_t id = 0; id < e->n_vertices; id++) {
//
//      cs_lnum_t v_id = e->vertex_ids[id];
//
//      e->coord_shift[id][0] = 0.;
//      e->coord_shift[id][1] = 0.;
//      /* Percentage of the original z coordinate */
//      e->coord_shift[id][2] = vtx_coords[v_id][2]-1;
//    }
//
//    /* Extrude mesh with this */
//
//    cs_mesh_extrude_face_info_destroy(&efi);
//
//    cs_mesh_extrude(mesh,
//                    e,
//                    true); /* Maintain group classes of interior
//                              faces previously on boundary */
//
//    cs_mesh_extrude_vectors_destroy(&e);
//  }
/*----------------------------------------------------------------------------
 GROUND DISTRICT
 *----------------------------------------------------------------------------*/
{
    /* Collect study domain data */
    double Data[5];    // I'm interested in this information
    FILE *file = fopen("cylinder.txt", "r"); // open file
    for(int i = 0; i < 5; i++) // each loop will read new line of file; i<3 for 3 lines in file
    {
        fscanf(file, "%*s %*s %lf", &Data[i]); //store info in Data array
    }
    fclose(file);
    float max_height; // store data in respective variables
    float star_height;
    float cylinder_height;
    float district_radius;
    float salome_radius;
    max_height = Data[0];
    star_height = Data[1];
    cylinder_height = Data[2];
    district_radius = Data[3];
    salome_radius = Data[4];

    cs_lnum_t   n_selected_faces = 0;
    cs_lnum_t  *selected_faces = NULL;

    const char criteria[] = "GROUND";

    BFT_MALLOC(selected_faces, mesh->n_b_faces, cs_lnum_t);
    cs_selector_get_b_face_list(criteria,
                                &n_selected_faces,
                                selected_faces);

    cs_lnum_t   n_selected_elts = 0;
    cs_lnum_t  *selected_futuresol_temp = NULL;
    cs_lnum_t  *selected_futuresol = NULL;
    cs_lnum_t   n_selected_futuresol = 0;
    cs_real_t rayon_cible = district_radius + max_height;

    BFT_MALLOC(selected_futuresol_temp, mesh->n_b_faces, cs_lnum_t);
    for (cs_lnum_t face_id = 0; face_id < mesh->n_b_faces; face_id++){
      selected_futuresol_temp[face_id]=0;
    }

    cs_mesh_quantities_t *mq = cs_mesh_quantities_create();
    // First : compute temporary mesh_quantities
    // Careful:  needs to be freed at the end of the file
    cs_mesh_quantities_compute_preprocess(mesh,mq);

    // Get meshquantities needed for the iterative process
    const cs_real_3_t *restrict b_face_cog= (const cs_real_3_t *restrict)mq->b_face_cog;
    const cs_real_3_t *restrict b_face_normal= (const cs_real_3_t *restrict)mq->b_face_normal;
    for (cs_lnum_t face_id= 0; face_id < n_selected_faces; face_id++){
      cs_lnum_t selected_face = selected_faces[face_id];
      cs_real_3_t normale;
      cs_math_3_normalize(b_face_normal[selected_face],normale);
      if(fabs(normale[2])>0.5 && sqrt(cs_math_pow2(b_face_cog[selected_face][0])+cs_math_pow2(b_face_cog[selected_face][1]))>rayon_cible){
        selected_futuresol_temp[selected_face] = 1;
        n_selected_futuresol++;
      }
    }

    BFT_MALLOC(selected_futuresol, n_selected_futuresol , cs_lnum_t);
    n_selected_futuresol = 0;

    for (cs_lnum_t face_id = 0; face_id < mesh->n_b_faces; face_id++){
      if (selected_futuresol_temp[face_id]>0.5){
        selected_futuresol[n_selected_futuresol]=face_id;
        n_selected_futuresol++;
      }
    }
    cs_mesh_group_b_faces_add(mesh,
                              "GROUND_EXT",
                              n_selected_futuresol,
                              selected_futuresol);
    BFT_FREE(selected_faces);
    BFT_FREE(selected_futuresol_temp);
    BFT_FREE(selected_futuresol);

    /* Mark mesh as modified to save it */

    mesh->modified |= CS_MESH_MODIFIED;
  }
}

/*----------------------------------------------------------------------------*/

END_C_DECLS
