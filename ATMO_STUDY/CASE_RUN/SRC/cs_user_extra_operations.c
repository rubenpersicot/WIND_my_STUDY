/*============================================================================
 * This function is called at the end of each time step, and has a very
 *  general purpose
 *  (i.e. anything that does not have another dedicated user function)
 *============================================================================*/

/* VERS */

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

#if defined(HAVE_MPI)
#include <mpi.h>
#endif

/*----------------------------------------------------------------------------
 * PLE library headers
 *----------------------------------------------------------------------------*/

#include <ple_coupling.h>

/*----------------------------------------------------------------------------
 * Local headers
 *----------------------------------------------------------------------------*/

#include "cs_headers.h"

/*----------------------------------------------------------------------------*/

BEGIN_C_DECLS

/*----------------------------------------------------------------------------*/
/*!
 * \file cs_user_extra_operations.c
 *
 * \brief This function is called at the end of each time step, and has a very
 * general purpose (i.e. anything that does not have another dedicated
 * user function)
 */
/*----------------------------------------------------------------------------*/

/*============================================================================
 * User function definitions
 *============================================================================*/
/*============================================================================
 * This function is called at the end of each time step, and has a very
 *  general purpose
 *  (i.e. anything that does not have another dedicated user function)
 *============================================================================*/

/* Code_Saturne version 6.0-beta */

/*
  This file is part of Code_Saturne, a general-purpose CFD tool.
  Copyright (C) 1998-2019 EDF S.A.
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

#ifndef _GNU_SOURCE
#define _GNU_SOURCE 1
#endif

#include "cs_defs.h"

/*----------------------------------------------------------------------------
 * Standard C library headers
 *----------------------------------------------------------------------------*/

#include <assert.h>
#include <math.h>
#include <stdio.h>

#include <stdlib.h>
#include <string.h>
#if defined(HAVE_MPI)
#include <mpi.h>
#endif

/*----------------------------------------------------------------------------
 * PLE library headers
 *----------------------------------------------------------------------------*/

#include <ple_coupling.h>

/*----------------------------------------------------------------------------
 *  Local headers
 *----------------------------------------------------------------------------*/

#include "bft_mem.h"
#include "bft_error.h"
#include "bft_printf.h"

#include "cs_base.h"
#include "cs_field.h"
#include "cs_field_pointer.h"
#include "cs_field_operator.h"
#include "cs_mesh.h"
#include "cs_mesh_quantities.h"
#include "cs_halo.h"
#include "cs_halo_perio.h"
#include "cs_log.h"
#include "cs_parall.h"
#include "cs_parameters.h"
#include "cs_prototypes.h"
#include "cs_time_step.h"
#include "cs_turbomachinery.h"
#include "cs_selector.h"

#include "cs_post.h"

/*----------------------------------------------------------------------------
 *  Header for the current file
 *----------------------------------------------------------------------------*/

#include "cs_prototypes.h"

/*----------------------------------------------------------------------------*/

BEGIN_C_DECLS


/*----------------------------------------------------------------------------
 * Creation of dat files containing the velocity measured for each Wind Box located around the star building
 *----------------------------------------------------------------------------*/
//void
//cs_user_extra_operations_initialize(cs_domain_t     *domain)
//{
//  const cs_mesh_t *m = domain->mesh;
//  cs_lnum_t n_zones = cs_volume_zone_n_zones();
//  const cs_mesh_quantities_t *mq = domain->mesh_quantities;
//  const int n_cells = m->n_cells;
//
//  bft_printf("INITIALIZE\n");
//
//  char file_name[256];
//  if (cs_glob_rank_id < 1) { /* Only the first rank write something */
//    bft_printf("dans le IF\n");
//    const char *prefix = "velocity_roof_";
//    int i;
//    FILE *f;
//    for(i=2; i<n_zones; i++)
//    {
//      const cs_zone_t *z = cs_volume_zone_by_id(i);
//      char *name = z->name;
//      strcpy(file_name, prefix);
//      strcat(file_name, name);
//      strcat(file_name, ".dat");
//      f = fopen(file_name,"a");
//      fprintf(f,"# N, Time, Mean_vel, x_vel, y_vel, z_vel\n");
//      fclose(f);
//    }
//  }
//
//}


/*----------------------------------------------------------------------------
 * Save data collected by each Wind Box
 *----------------------------------------------------------------------------*/

//void
//cs_user_extra_operations(cs_domain_t     *domain){
//{
//
//  /* Local variables */
//  int nt_cur = domain->time_step->nt_cur;
//
//  const cs_mesh_t *m = domain->mesh;
//  const cs_mesh_quantities_t *mq = domain->mesh_quantities;
//
//  const cs_real_t *cell_vol = mq->cell_vol;
//
//  int i;
//
//  cs_lnum_t n_zones = cs_volume_zone_n_zones();
//  for(i=2; i<n_zones; i++)
//  {
//
//    const cs_zone_t *z = cs_volume_zone_by_id(i);
//
//    /* Get physical fields */
//    const cs_real_3_t *vel = (cs_real_3_t *)CS_F_(vel)->val;
//
//    cs_real_t norm_vel = 0.;
//    cs_real_t x_vel = 0.;
//    cs_real_t y_vel = 0.;
//    cs_real_t z_vel = 0.;
//
//    /* Loop over elts of the zone */
//    for (cs_lnum_t elt_id = 0; elt_id < z->n_elts; elt_id++) {
//      const cs_lnum_t cell_id = z->elt_ids[elt_id];
//      norm_vel += cs_math_3_norm(vel[cell_id]) * cell_vol[cell_id];
//      x_vel += vel[cell_id][0] * cell_vol[cell_id];
//      y_vel += vel[cell_id][1] * cell_vol[cell_id];
//      z_vel += vel[cell_id][2] * cell_vol[cell_id];
//
//    }
//
//    /* Sum of values on all ranks (parallel calculations) */
//
//    cs_parall_sum(1, CS_DOUBLE, &norm_vel);
//    cs_parall_sum(1, CS_DOUBLE, &x_vel);
//    cs_parall_sum(1, CS_DOUBLE, &y_vel);
//    cs_parall_sum(1, CS_DOUBLE, &z_vel);
//
//    norm_vel /= z->measure;
//    x_vel /= z->measure;
//    y_vel /= z->measure;
//    z_vel /= z->measure;
//
//    /*  Write
//      ========*/
//
//    if (cs_glob_rank_id < 1) { /* Only the first rank write something */
//      char file_name[256];
//      FILE *f;
//      const char *prefix = "velocity_roof_";
//      char *name = z->name;
//      strcpy(file_name, prefix);
//      strcat(file_name, name);
//      strcat(file_name, ".dat");
//      f = fopen(file_name,"a");
//      fprintf(f,"%10d %12.8e %12.8e %12.8e %12.8e %12.8e\n",
//          domain->time_step->nt_cur,
//          domain->time_step->t_cur,
//          norm_vel,
//          x_vel,
//          y_vel,
//          z_vel);
//      fclose(f);
//    }
//  }
//}

//{
//  /* get total number of fields */
//  int n_fields = cs_field_n_fields();
//
//  /* get time step structure */
//  cs_time_step_t *ts = cs_get_glob_time_step();
//
//  /* declare a C structure holding solving information values */
//  cs_solving_info_t sinfo;
//
//  bool cved = true;
//
//  /* criterion is set here to 1e-3 */
//  cs_real_t epsres_velocity = 1e-4;
//  cs_real_t epsres_k =1e-2;
//  cs_real_t epsres_epsi = 1e-2;
//  /* loop over all fields */
//  for (int f_id = 0; f_id < n_fields; f_id++) {
//    cs_field_t *f = cs_field_by_id(f_id);
//
//    /* filter fields of type variable (i.e. the solved ones) */
//    if (f->type & CS_FIELD_VARIABLE) {
//
//      if (f->id==CS_F_(k)->id){
//        /* get solving info structure for current field */
//        cs_field_get_key_struct(f, cs_field_key_id("solving_info"), &sinfo);
//
//        /* has the value of the L2 time residual decreased below criterion ? */
//        cved = cved && (sinfo.l2residual  <= epsres_k);
//      }
//      else if (f->id==CS_F_(eps)->id){
//        /* get solving info structure for current field */
//        cs_field_get_key_struct(f, cs_field_key_id("solving_info"), &sinfo);
//
//        /* has the value of the L2 time residual decreased below criterion ? */
//        cved = cved && (sinfo.l2residual  <= epsres_epsi);
//      }
//      else {
//        /* get solving info structure for current field */
//        cs_field_get_key_struct(f, cs_field_key_id("solving_info"), &sinfo);
//
//        /* has the value of the L2 time residual decreased below criterion ? */
//        cved = cved && (sinfo.l2residual  <= epsres_velocity);
//      }
//    }
// }
//
//  /* if current iteration is the second to last one, nothing to do */
//  cved = cved && (ts->nt_cur < ts->nt_max) && ((ts->nt_cur-ts->nt_prev)>2);
//
//  /* otherwise if converged */
//  if (cved) {
//    /* set maximum number of iteration to the next one */
//    ts->nt_max = ts->nt_cur+500;
//
//    /* Warning: L2 time residual is computed after extra operations */
//    bft_printf("Converged at %d\n",ts->nt_max);
//  }
//
//  int nt_cur = domain->time_step->nt_cur;
//  int nt_max = domain->time_step->nt_max;
//
//}
//}
/*----------------------------------------------------------------------------*/

END_C_DECLS
