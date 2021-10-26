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

/*=============================================================================
 * Local Macro definitions and structure definitions
 *============================================================================*/


/*----------------------------------------------------------------------------*/
/*!
 * \file cs_user_extra_operations-scalar_balance.c
 *
 * \brief This function is called at the end of each time step, and has a very
 * general purpose (i.e. anything that does not have another dedicated
 * user function).
 *
 * \param[in, out]  domain   pointer to a cs_domain_t structure
 */
/*----------------------------------------------------------------------------*/

/*============================================================================
 * User function definitions
 *============================================================================*/
/*----------------------------------------------------------------------------*/
/*!
 * \brief Initialize variables.
 *
 * This function is called at beginning of the computation
 * (restart or not) before the time step loop.
 *
 * This is intended to initialize or modify (when restarted)
 * variable and time step values.

 * \param[in, out]  domain   pointer to a cs_domain_t structure
 */
/*----------------------------------------------------------------------------*/

void
cs_user_extra_operations_initialize(cs_domain_t     *domain)
{
  const cs_mesh_t *m = domain->mesh;
  cs_lnum_t n_zones = cs_volume_zone_n_zones();
  const cs_mesh_quantities_t *mq = domain->mesh_quantities;
  const int n_cells = m->n_cells;

  bft_printf("INITIALIZE\n");

  char file_name[256];
  if (cs_glob_rank_id < 1) { /* Only the first rank write something */
    bft_printf("dans le IF\n");
    const char *prefix = "velocity_roof_";
    int i;
    FILE *f;
    for(i=2; i<n_zones; i++)
    {
      const cs_zone_t *z = cs_volume_zone_by_id(i);
      char *name = z->name;
      strcpy(file_name, prefix);
      strcat(file_name, name);
      strcat(file_name, ".dat");
      f = fopen(file_name,"a");
      fprintf(f,"# N, Time, Mean_vel, x_vel, y_vel, z_vel\n");
      fclose(f);
    }
  }

}


/*----------------------------------------------------------------------------
 * Example for scalar balance.
 *----------------------------------------------------------------------------*/

void
cs_user_extra_operations(cs_domain_t     *domain)
{

  /* Local variables */
  int nt_cur = domain->time_step->nt_cur;

  const cs_mesh_t *m = domain->mesh;
  const cs_mesh_quantities_t *mq = domain->mesh_quantities;

  const cs_real_t *cell_vol = mq->cell_vol;

  int i;

  cs_lnum_t n_zones = cs_volume_zone_n_zones();
  for(i=2; i<n_zones; i++)
  {

    const cs_zone_t *z = cs_volume_zone_by_id(i);

    /* Get physical fields */
    const cs_real_3_t *vel = (cs_real_3_t *)CS_F_(vel)->val;
  
    cs_real_t norm_vel = 0.;
    cs_real_t x_vel = 0.;
    cs_real_t y_vel = 0.;
    cs_real_t z_vel = 0.;

    /* Loop over elts of the zone */
    for (cs_lnum_t elt_id = 0; elt_id < z->n_elts; elt_id++) {
      const cs_lnum_t cell_id = z->elt_ids[elt_id];
      norm_vel += cs_math_3_norm(vel[cell_id]) * cell_vol[cell_id];
      x_vel += vel[cell_id][0] * cell_vol[cell_id];
      y_vel += vel[cell_id][1] * cell_vol[cell_id];
      z_vel += vel[cell_id][2] * cell_vol[cell_id];
  
    }

    /* Sum of values on all ranks (parallel calculations) */

    cs_parall_sum(1, CS_DOUBLE, &norm_vel);
    cs_parall_sum(1, CS_DOUBLE, &x_vel);
    cs_parall_sum(1, CS_DOUBLE, &y_vel);
    cs_parall_sum(1, CS_DOUBLE, &z_vel);

    norm_vel /= z->measure;
    x_vel /= z->measure;
    y_vel /= z->measure;
    z_vel /= z->measure;

    /*  Write
      ========*/
  
    if (cs_glob_rank_id < 1) { /* Only the first rank write something */
      char file_name[256];
      FILE *f;
      const char *prefix = "velocity_roof_";
      char *name = z->name;
      strcpy(file_name, prefix);
      strcat(file_name, name);
      strcat(file_name, ".dat");
      f = fopen(file_name,"a");
      fprintf(f,"%10d %12.8e %12.8e %12.8e %12.8e %12.8e\n",
          domain->time_step->nt_cur,
          domain->time_step->t_cur,
          norm_vel,
          x_vel,
          y_vel,
          z_vel);
      fclose(f);
    }
  }

}

/*----------------------------------------------------------------------------*/

END_C_DECLS
