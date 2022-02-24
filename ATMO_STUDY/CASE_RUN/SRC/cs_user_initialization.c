/*============================================================================
 * User initialization prior to solving time steps.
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
#include "gdal.h"
#include "cpl_conv.h"
/*----------------------------------------------------------------------------*/

BEGIN_C_DECLS

/*----------------------------------------------------------------------------*/
/*!
 * \file cs_user_initialization-base.c
 *
 * \brief Initialization prior to solving time steps.
 *        Basic examples
 *
 * See \ref cs_user_initialization for examples.
 */
/*----------------------------------------------------------------------------*/

/*============================================================================
 * User function definitions
 *============================================================================*/

/*----------------------------------------------------------------------------*/
/*!
 * \file cs_user_initialization.c
 *
 * \brief Initialize variables.
 *
 * This function is called at beginning of the computation
 * (restart or not) before the time step loop.
 *
 * This is intended to initialize or modify (when restarted)
 * variable and time step values.
 *
 * \param[in, out]  domain   pointer to a cs_domain_t structure
 */
/*----------------------------------------------------------------------------*/

void
cs_user_initialization(cs_domain_t     *domain)
{
	{
		  const cs_mesh_t *m = domain->mesh;
		  const cs_mesh_quantities_t *mq = domain->mesh_quantities;
		  char name[128];
		  GDALDatasetH *hDataset = NULL;
		  GDALDriverH   hDriver;
		  double        adfGeoTransform[6];
		  double invadfGeoTransform[6];
		  int temporary_value =0;
		  
		  sprintf(name,"rugosity.tif");
		  GDALAllRegister();
		  bft_printf("Fichier raster lu : %s \n",name);
		  hDataset = GDALOpen(name, GA_ReadOnly);
		  hDriver = GDALGetDatasetDriver(hDataset);
		  
		  bft_printf("Driver: %s/%s\n",
			      GDALGetDriverShortName(hDriver),
			      GDALGetDriverLongName(hDriver));
		  
		  bft_printf("Size is %dx%dx%d (in pixels)\n",
			      GDALGetRasterXSize(hDataset),
			      GDALGetRasterYSize(hDataset),
			      GDALGetRasterCount(hDataset));
		  
		  temporary_value = GDALGetGeoTransform(hDataset, adfGeoTransform); 
		  bft_printf("Origin (top-left corner) = (%.6f,%.6f)\n",
			      adfGeoTransform[0], adfGeoTransform[3]);
		  bft_printf("Pixel Size = (%.6f,%.6f)\n",
			      adfGeoTransform[1], adfGeoTransform[5]);
		 
		  bft_printf("Total Size of the Picture is %fx%f (in meters) \n", 
			       adfGeoTransform[1]*GDALGetRasterXSize(hDataset),
			      -1*adfGeoTransform[5]*GDALGetRasterYSize(hDataset));
		  
		  temporary_value = GDALInvGeoTransform(adfGeoTransform, &invadfGeoTransform);
		  
		  GDALRasterBandH hBand;
		  int             nBandXSize, nBandYSize;
		  int             bGotMin, bGotMax;
		  double          adfMinMax[2];

		  hBand = GDALGetRasterBand(hDataset, 1);
		  nBandXSize= GDALGetRasterBandXSize(hBand);
		  nBandYSize= GDALGetRasterBandYSize(hBand);
		  
		  bft_printf("Band=%dx%d Type=%s, ColorInterp=%s\n",
			      nBandXSize, nBandYSize,
			      GDALGetDataTypeName(GDALGetRasterDataType(hBand)),
			      GDALGetColorInterpretationName(
			      GDALGetRasterColorInterpretation(hBand)));
		 
		  adfMinMax[0] = GDALGetRasterMinimum(hBand, &bGotMin);
		  adfMinMax[1] = GDALGetRasterMaximum(hBand, &bGotMax);
		  if(!(bGotMin && bGotMax)){
		    GDALComputeRasterMinMax(hBand, TRUE, adfMinMax);
		  }
		  bft_printf("Min=%.3f, Max=%.3f\n", adfMinMax[0], adfMinMax[1]);
		  if(GDALGetRasterColorTable(hBand) != NULL){
		      bft_printf("Band has a color table with %d entries.\n",
				  GDALGetColorEntryCount(GDALGetRasterColorTable(hBand)));
		  }
		  
		  cs_lnum_t n_sol_faces = 0;
		  cs_lnum_t *b_face_ids = NULL;
		  int z_rug=0;
		  cs_lnum_t face_id=0;
		  
		  BFT_MALLOC(b_face_ids, m->n_b_faces, cs_lnum_t);
		  cs_selector_get_b_face_list("GROUND", &n_sol_faces, b_face_ids);

		  double pixel_f_x=0;
		  double pixel_f_y=0;
		  double x_centerface=0;
		  double y_centerface=0;
		  float *pafScanline=NULL;
		  int   nXSize = 1 ;
		  int   nYSize = 1 ; 
		  pafScanline = (float *) CPLMalloc(sizeof(float)*nXSize*nYSize);
		  
		  cs_field_t *roughness_zone = cs_field_by_name("roughness_zone");
		  cs_field_t *gdalroughness = cs_field_by_name("gdalroughness");
		  
		  for (cs_lnum_t face_count=0; face_count < n_sol_faces; face_count ++){
		    face_id=b_face_ids[face_count];
		    roughness_zone->val[face_id]=0.00;
		  }


		   /* Collect study domain data */
		    double Data[2];    // I'm interested in this information
		    FILE *file = fopen("centroid.txt", "r"); // open file
		    for(int i = 0; i < 3; i++) // each loop will read new line of file; i<3 for 3 lines in file
		    {
			fscanf(file, "%*s %*s %lf", &Data[i]); //store info in Data array
		    }
		    fclose(file);
		    float x_0; // store data in respective variables
		    float y_0;
		    x_0 = Data[0];
		    y_0 = Data[1];

		  for (cs_lnum_t face_count=0; face_count < n_sol_faces; face_count ++){
		    face_id=b_face_ids[face_count];
		    x_centerface=(mq->b_face_cog[face_id*3])+x_0;
		    y_centerface=(mq->b_face_cog[face_id*3+1])+y_0;
		    GDALApplyGeoTransform(invadfGeoTransform, x_centerface, y_centerface, &pixel_f_x, &pixel_f_y);
		    GDALRasterIO( hBand, GF_Read, pixel_f_x, pixel_f_y, nXSize, nYSize,
				  pafScanline, nXSize, nYSize, GDT_Float32,
				  0, 0);
		    roughness_zone->val[face_id]= *pafScanline;
		  }
		  CPLFreeConfig();
		  GDALClose(hDataset);
		  
		  for (cs_lnum_t face_count=0; face_count < n_sol_faces; face_count ++){
		    face_id=b_face_ids[face_count];
		    gdalroughness->val[face_id]=0.00;
		  } 
		    
		  for (cs_lnum_t face_count=0; face_count < n_sol_faces; face_count ++){
		    face_id=b_face_ids[face_count];
		    z_rug=roughness_zone->val[face_id];
		    /* Reference : ROUGHNESS LENGTH CLASSIFICATION OF CORINE LAND COVER CLASSES
		    Julieta Silva et al. doi=10.1.1.608.2707 */
		    if (z_rug == 311 || z_rug == 312 || z_rug == 313)
		    //Broad-leaved forest, Coniferous forest, Mixed forest
			gdalroughness->val[face_id]=0.75;
		    else if (z_rug == 141 || z_rug == 324 || z_rug == 334)
		    //Green urban areas, Transitional woodland/shrub, Burnt areas
			gdalroughness->val[face_id]=0.6;
		    /*else if (z_rug == 133 || z_rug == 121 || z_rug==142 || z_rug==123)
		    //Discontinuous urban fabric, Construction sites, Industrial or commercial units, Sport and leisure facilities, Port areas
			gdalroughness->val[face_id]=0.5;*/
		    else if (z_rug == 242 || z_rug == 243 || z_rug == 244)
		    //Agro-forestry areas, Complex cultivation patterns, Land principally occupied by agriculture, with significant areas of natural vegetation
			gdalroughness->val[face_id]=0.3;
		    else if (z_rug == 241 || z_rug == 221 || z_rug == 222 || z_rug == 223)
		    //Annual crops associated with permanent crops, Fruit trees and berry plantations, Vineyard, Olive groves
			gdalroughness->val[face_id]=0.1;
		    else if (z_rug == 122)
		    //Road and rail networks and associated land
			gdalroughness->val[face_id]=0.075;
		    else if (z_rug == 211 || z_rug == 212 || z_rug == 213 || z_rug == 411 || z_rug == 421)
		    //Non-irrigated arable land, Permanently irrigated land, Rice fields, Salt marshes
			gdalroughness->val[face_id]=0.05;
		    else if (z_rug == 321 || z_rug == 322 || z_rug == 323 || z_rug == 231)
		    //Sclerophylous vegetation, Moors and heathland, Natural grassland, Pastures
			gdalroughness->val[face_id]=0.03;
		    else if (z_rug == 131 || z_rug == 132 || z_rug == 124 || z_rug == 332 || z_rug == 333)
		    //Dump sites, Mineral extraction sites, Airports, Bare rock, Sparsely vegetated areas
			gdalroughness->val[face_id]=0.005;
		    else if (z_rug == 335)
		    // Glaciers and perpetual snow
			gdalroughness->val[face_id]=0.001;
		    else if (z_rug == 422 || z_rug == 412 || z_rug == 423)
		    // Peatbogs, Salines, Intertidal flats
			gdalroughness->val[face_id]=0.0005;
		    else if (z_rug == 331)
		    //Beaches, dunes, and sand plains
			gdalroughness->val[face_id]=0.0003;
		    else if (z_rug == 511 || z_rug == 512 || z_rug == 523 || z_rug == 522 || z_rug == 521)
		    //Water courses, Water bodies, Coastal lagoons, Estuaries, Sea and ocean
			gdalroughness->val[face_id]=0.0001;
		    else
			gdalroughness->val[face_id]=0.01;
		  }
		  BFT_FREE(b_face_ids);
	}

	{

		  const cs_mesh_t *m = domain->mesh;
		  const cs_mesh_quantities_t *mq = domain->mesh_quantities;
		  char name[128];
		  GDALDatasetH *hDataset = NULL;
		  GDALDriverH   hDriver;
		  double        adfGeoTransform[6];
		  double invadfGeoTransform[6];
		  int temporary_value =0;

		  sprintf(name,"rugosity.tif");
		  GDALAllRegister();
		  bft_printf("DANS LE EXT");
		  bft_printf("Fichier raster lu : %s \n",name);
		  hDataset = GDALOpen(name, GA_ReadOnly);
		  hDriver = GDALGetDatasetDriver(hDataset);

		  bft_printf("Driver: %s/%s\n",
			      GDALGetDriverShortName(hDriver),
			      GDALGetDriverLongName(hDriver));

		  bft_printf("Size is %dx%dx%d (in pixels)\n",
			      GDALGetRasterXSize(hDataset),
			      GDALGetRasterYSize(hDataset),
			      GDALGetRasterCount(hDataset));

		  temporary_value = GDALGetGeoTransform(hDataset, adfGeoTransform);
		  bft_printf("Origin (top-left corner) = (%.6f,%.6f)\n",
			      adfGeoTransform[0], adfGeoTransform[3]);
		  bft_printf("Pixel Size = (%.6f,%.6f)\n",
			      adfGeoTransform[1], adfGeoTransform[5]);

		  bft_printf("Total Size of the Picture is %fx%f (in meters) \n",
			       adfGeoTransform[1]*GDALGetRasterXSize(hDataset),
			      -1*adfGeoTransform[5]*GDALGetRasterYSize(hDataset));

		  temporary_value = GDALInvGeoTransform(adfGeoTransform, &invadfGeoTransform);

		  GDALRasterBandH hBand;
		  int             nBandXSize, nBandYSize;
		  int             bGotMin, bGotMax;
		  double          adfMinMax[2];

		  hBand = GDALGetRasterBand(hDataset, 1);
		  nBandXSize= GDALGetRasterBandXSize(hBand);
		  nBandYSize= GDALGetRasterBandYSize(hBand);

		  bft_printf("Band=%dx%d Type=%s, ColorInterp=%s\n",
			      nBandXSize, nBandYSize,
			      GDALGetDataTypeName(GDALGetRasterDataType(hBand)),
			      GDALGetColorInterpretationName(
			      GDALGetRasterColorInterpretation(hBand)));

		  adfMinMax[0] = GDALGetRasterMinimum(hBand, &bGotMin);
		  adfMinMax[1] = GDALGetRasterMaximum(hBand, &bGotMax);
		  if(!(bGotMin && bGotMax)){
		    GDALComputeRasterMinMax(hBand, TRUE, adfMinMax);
		  }
		  bft_printf("Min=%.3f, Max=%.3f\n", adfMinMax[0], adfMinMax[1]);
		  if(GDALGetRasterColorTable(hBand) != NULL){
		      bft_printf("Band has a color table with %d entries.\n",
				  GDALGetColorEntryCount(GDALGetRasterColorTable(hBand)));
		  }

		  cs_lnum_t n_sol_faces = 0;
		  cs_lnum_t *b_face_ids = NULL;
		  int z_rug=0;
		  cs_lnum_t face_id=0;

		  BFT_MALLOC(b_face_ids, m->n_b_faces, cs_lnum_t);
		  cs_selector_get_b_face_list("GROUND_EXT", &n_sol_faces, b_face_ids);

		  double pixel_f_x=0;
		  double pixel_f_y=0;
		  double x_centerface=0;
		  double y_centerface=0;
		  float *pafScanline=NULL;
		  int   nXSize = 1 ;
		  int   nYSize = 1 ;
		  pafScanline = (float *) CPLMalloc(sizeof(float)*nXSize*nYSize);

		  cs_field_t *roughness_zone_ext = cs_field_by_name("roughness_zone_ext");
		  cs_field_t *gdalroughness_ext = cs_field_by_name("gdalroughness_ext");

		  for (cs_lnum_t face_count=0; face_count < n_sol_faces; face_count ++){
		    face_id=b_face_ids[face_count];
		    roughness_zone_ext->val[face_id]=0.00;
		  }


		   /* Collect study domain data */
		    double Data[2];    // I'm interested in this information
		    FILE *file = fopen("centroid.txt", "r"); // open file
		    for(int i = 0; i < 3; i++) // each loop will read new line of file; i<3 for 3 lines in file
		    {
			fscanf(file, "%*s %*s %lf", &Data[i]); //store info in Data array
		    }
		    fclose(file);
		    float x_0; // store data in respective variables
		    float y_0;
		    x_0 = Data[0];
		    y_0 = Data[1];

		  for (cs_lnum_t face_count=0; face_count < n_sol_faces; face_count ++){
		    face_id=b_face_ids[face_count];
		    x_centerface=(mq->b_face_cog[face_id*3])+x_0;
		    y_centerface=(mq->b_face_cog[face_id*3+1])+y_0;
		    GDALApplyGeoTransform(invadfGeoTransform, x_centerface, y_centerface, &pixel_f_x, &pixel_f_y);
		    GDALRasterIO( hBand, GF_Read, pixel_f_x, pixel_f_y, nXSize, nYSize,
				  pafScanline, nXSize, nYSize, GDT_Float32,
				  0, 0);
		    roughness_zone_ext->val[face_id]= *pafScanline;
		  }
		  CPLFreeConfig();
		  GDALClose(hDataset);

		  for (cs_lnum_t face_count=0; face_count < n_sol_faces; face_count ++){
		    face_id=b_face_ids[face_count];
		    gdalroughness_ext->val[face_id]=0.00;
		  }

		  for (cs_lnum_t face_count=0; face_count < n_sol_faces; face_count ++){
		    face_id=b_face_ids[face_count];
		    z_rug=roughness_zone_ext->val[face_id];
		    /* Reference : ROUGHNESS LENGTH CLASSIFICATION OF CORINE LAND COVER CLASSES
		    Julieta Silva et al. doi=10.1.1.608.2707 */
		    if (z_rug==111)
		    //Continuous urban traffic
			gdalroughness_ext->val[face_id]=1.2;
		    else if (z_rug == 311 || z_rug == 312 || z_rug == 313)
		    //Broad-leaved forest, Coniferous forest, Mixed forest
			gdalroughness_ext->val[face_id]=0.75;
		    else if (z_rug == 141 || z_rug == 324 || z_rug == 334)
		    //Green urban areas, Transitional woodland/shrub, Burnt areas
			gdalroughness_ext->val[face_id]=0.6;
		    else if (z_rug == 112 || z_rug == 133 || z_rug == 121 || z_rug==142 || z_rug==123)
		    //Discontinuous urban fabric, Construction sites, Industrial or commercial units, Sport and leisure facilities, Port areas
			gdalroughness_ext->val[face_id]=0.5;
		    else if (z_rug == 242 || z_rug == 243 || z_rug == 244)
		    //Agro-forestry areas, Complex cultivation patterns, Land principally occupied by agriculture, with significant areas of natural vegetation
			gdalroughness_ext->val[face_id]=0.3;
		    else if (z_rug == 241 || z_rug == 221 || z_rug == 222 || z_rug == 223)
		    //Annual crops associated with permanent crops, Fruit trees and berry plantations, Vineyard, Olive groves
			gdalroughness_ext->val[face_id]=0.1;
		    else if (z_rug == 122)
		    //Road and rail networks and associated land
			gdalroughness_ext->val[face_id]=0.075;
		    else if (z_rug == 211 || z_rug == 212 || z_rug == 213 || z_rug == 411 || z_rug == 421)
		    //Non-irrigated arable land, Permanently irrigated land, Rice fields, Salt marshes
			gdalroughness_ext->val[face_id]=0.05;
		    else if (z_rug == 321 || z_rug == 322 || z_rug == 323 || z_rug == 231)
		    //Sclerophylous vegetation, Moors and heathland, Natural grassland, Pastures
			gdalroughness_ext->val[face_id]=0.03;
		    else if (z_rug == 131 || z_rug == 132 || z_rug == 124 || z_rug == 332 || z_rug == 333)
		    //Dump sites, Mineral extraction sites, Airports, Bare rock, Sparsely vegetated areas
			gdalroughness_ext->val[face_id]=0.005;
		    else if (z_rug == 335)
		    // Glaciers and perpetual snow
			gdalroughness_ext->val[face_id]=0.001;
		    else if (z_rug == 422 || z_rug == 412 || z_rug == 423)
		    // Peatbogs, Salines, Intertidal flats
			gdalroughness_ext->val[face_id]=0.0005;
		    else if (z_rug == 331)
		    //Beaches, dunes, and sand plains
			gdalroughness_ext->val[face_id]=0.0003;
		    else if (z_rug == 511 || z_rug == 512 || z_rug == 523 || z_rug == 522 || z_rug == 521)
		    //Water courses, Water bodies, Coastal lagoons, Estuaries, Sea and ocean
			gdalroughness_ext->val[face_id]=0.0001;
		    else
			gdalroughness_ext->val[face_id]=0.01;
		  }
		  BFT_FREE(b_face_ids);
	}
}

/*----------------------------------------------------------------------------*/

END_C_DECLS
