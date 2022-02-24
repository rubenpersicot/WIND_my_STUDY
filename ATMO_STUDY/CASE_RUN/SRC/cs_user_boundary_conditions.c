/*============================================================================
 * User definition of boundary conditions.
 *============================================================================*/

/* code_saturne version 6.3-alpha */

/*
  This file is part of Code_Saturne, a general-purpose CFD tool.

  Copyright (C) 1998-2020 EDF S.A.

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
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

/*----------------------------------------------------------------------------
 * Local headers
 *----------------------------------------------------------------------------*/

#include "cs_headers.h"
#include "gdal.h"
#include "cpl_conv.h"
/*----------------------------------------------------------------------------*/

BEGIN_C_DECLS

/*=============================================================================
 * Public function definitions
 *============================================================================*/

/*----------------------------------------------------------------------------*/
/*!
 * \brief User definition of boundary conditions
 *
 * \param[in]     nvar          total number of variable BC's
 * \param[in]     bc_type       boundary face types
 * \param[in]     icodcl        boundary face code
 *                                - 1  -> Dirichlet
 *                                - 2  -> convective outlet
 *                                - 3  -> flux density
 *                                - 4  -> sliding wall and u.n=0 (velocity)
 *                                - 5  -> friction and u.n=0 (velocity)
 *                                - 6  -> roughness and u.n=0 (velocity)
 *                                - 9  -> free inlet/outlet (velocity)
 *                                inflowing possibly blocked
 * \param[in]     rcodcl        boundary condition values
 *                                rcodcl(3) = flux density value
 *                                (negative for gain) in W/m2
 */
/*----------------------------------------------------------------------------*/

void
cs_user_boundary_conditions(int         nvar,
                            int         bc_type[],
                            int         icodcl[],
                            cs_real_t   rcodcl[])
{
  cs_field_t *f_roughness = cs_field_by_name("boundary_roughness");
  cs_field_t *f_thermal_roughness = cs_field_by_name("boundary_thermal_roughness");
  cs_field_t *gdalroughness = cs_field_by_name("gdalroughness");
  cs_field_t *gdalroughness_ext = cs_field_by_name("gdalroughness_ext");
  cs_field_t *clc_roughness = cs_field_by_name("CLC_roughness");

  cs_lnum_t n_sol_faces = 0;
  cs_lnum_t *b_face_ids = NULL;

  const cs_mesh_t *m = cs_glob_mesh;
  //const cs_mesh_quantities_t *mq = cs_glob_mesh_quantities;
  cs_lnum_t face_id=0;

  BFT_MALLOC(b_face_ids, m->n_b_faces, cs_lnum_t);

  cs_selector_get_b_face_list("GROUND", &n_sol_faces, b_face_ids);
  for (cs_lnum_t face_count=0; face_count < n_sol_faces; face_count ++){
    face_id=b_face_ids[face_count];
    f_roughness->val[face_id]= gdalroughness->val[face_id]; //gdalroughness->val[face_id];;
    f_thermal_roughness->val[face_id]=0.13;
  }
  cs_selector_get_b_face_list("GROUND_EXT", &n_sol_faces, b_face_ids);
  for (cs_lnum_t face_count=0; face_count < n_sol_faces; face_count ++){
    face_id=b_face_ids[face_count];
    f_roughness->val[face_id]=gdalroughness_ext->val[face_id];
    f_thermal_roughness->val[face_id]=0.13; //gdalroughness->val[face_id];
  }

  cs_selector_get_b_face_list("GROUND", &n_sol_faces, b_face_ids);
  for (cs_lnum_t face_count=0; face_count < n_sol_faces; face_count ++){
    face_id=b_face_ids[face_count];
    clc_roughness->val[face_id] = f_roughness->val[face_id];
  }

  BFT_FREE(b_face_ids);
}

/*----------------------------------------------------------------------------*/

END_C_DECLS
