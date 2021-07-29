/*
 * Generic surface mesh generation template.
 * This file describes how to use MG-PatchSurf
 * to generate a mesh from a given boundary mesh and parametrisation (cad_surf_t)
 */

using namespace std;
#include <string.h>
#include <iostream>
#include <sstream>
#include <stdlib.h>
#include <assert.h>

extern "C" {
#include <meshgems/meshgems.h>
#include <meshgems/patchsurf.h>
}

/* FOR OEM customers only, uncomment the following */
/* #include <meshgems_key_xxx.h> */

/**
 * Let's assume that the following structure holds data that
 * represents the input boundary mesh on client side. It could be a
 * database handle or anything else containing lineic mesh data.  We
 * will build the mesh_t object that accesses it.  See the file
 * meshgems/mesh.h for more detailed information.
 */

struct your_mesh_internal_data_t_ {
  /*    _your_mesh_data; */
};

typedef struct your_mesh_internal_data_t_ your_mesh_internal_data_t;

/**
 * Implementation of how the number of vertices in the mesh is obtained.
 * @param[out]	nbvtx	: the number of vertices
 * @param[in]     user_data	: a user pointer.
 * @return error code
 */

status_t mgtm_get_vertex_count(integer * nbvtx, void *user_data)
{
  your_mesh_internal_data_t *mm = (your_mesh_internal_data_t *) user_data;

  *nbvtx = 0;                   /* the number of vertex in your mesh */

  return STATUS_OK;
}

/**
 * Implementation of how the coordinates of a mesh vertex are obtained.
 * @param[in]	ivtx	: index of the desired vertex coordinates from 1 to nbvtx
 * @param[out]	xyz	: real[3] array containing the uv coordinates of the vertex xyz[3] would be 0
 * @param[in]	user_data: a user pointer.
 * @return error code
 */
status_t mgtm_get_vertex_uv_coordinates(integer ivtx, real * xyz,
                                     void *user_data)
{
  int j;
  your_mesh_internal_data_t *mm = (your_mesh_internal_data_t *) user_data;

  for (j = 0; j < 2; j++)
    xyz[j] = 0;                 /* j'th coordinate of the ivtx'th vertex */

  xyz[3] = 0;

  return STATUS_OK;
}

/**
 * Implementation of how the number of edges in the mesh is obtained.
 * @param[out]	nbedg	: the number of edges
 * @param[in]  user_data: a user pointer.
 * @return error code
 */
status_t mgtm_get_edge_count(integer * nbedge, void *user_data)
{
  your_mesh_internal_data_t *mm = (your_mesh_internal_data_t *) user_data;

  *nbedge = 0;                  /* the number of edge in your mesh */

  return STATUS_OK;
}

/**
 * Implementation of how the vertices of a mesh edge are obtained.
 * @param[in]	iedge	: index of the desired edge from 1 to nbedge
 * @param[out]	vedge	: integer[2] array containing the vertices of the edge
 * @param[in]	user_data: a user pointer.
 * @return error code
 */
status_t mgtm_get_edge_vertices(integer iedge, integer * vedge,
                                void *user_data)
{
  int j;
  your_mesh_internal_data_t *mm = (your_mesh_internal_data_t *) user_data;

  for (j = 0; j < 2; j++)
    vedge[j] = 0;               /* j'th vertex index of the iedge'th edge */

  return STATUS_OK;
}

/**
 * Implementation of how the tag of a mesh edge is obtained.
 * @param[in]	iedge	: index of the desired edge from 1 to nbedge
 * @param[out]	tag	: integer[1] array containing the tag of the iedge edge
 * @param[in]	user_data: a user pointer.
 * @return error code
 */
status_t mgtm_get_edge_tag(integer iedge, integer * tag, void *user_data)
{

  your_mesh_internal_data_t *mm = (your_mesh_internal_data_t *) user_data;

  *tag = 0;                     /* tag of the edge iedge */

  return STATUS_OK;
}

status_t import_boundary(your_mesh_internal_data_t * mdata,
			 context_t * ctx, mesh_t ** pmsh)
{
  status_t ret;
  mesh_t *msh = 0;

  assert(mdata);
  assert(ctx);
  ret = STATUS_OK;

  /*
   * Create the mesh_t structure holding the callbacks giving acces to your mesh data in
   * mdata
   */
  msh = mesh_new(ctx);
  if (!msh)
    return STATUS_NOMEM;

  /*
   * Set the mesh_t callback functions (see meshgems/mesh.h for more details).
   */

  ret = mesh_set_get_vertex_count(msh, mgtm_get_vertex_count, mdata);
  if (ret != STATUS_OK)
    return ret;

  ret =
      mesh_set_get_vertex_coordinates(msh, mgtm_get_vertex_uv_coordinates,
                                      mdata);
  if (ret != STATUS_OK)
    return ret;


  ret = mesh_set_get_edge_count(msh, mgtm_get_edge_count, mdata);
  if (ret != STATUS_OK)
    return ret;

  ret = mesh_set_get_edge_vertices(msh, mgtm_get_edge_vertices, mdata);
  if (ret != STATUS_OK)
    return ret;

  ret = mesh_set_get_edge_tag(msh, mgtm_get_edge_tag, mdata);
  if (ret != STATUS_OK)
    return ret;

  *pmsh = msh;

  return ret;
}

/* This is the interrupt callback. MG-PatchSurf will call this
 * function regularily to check whether it should stop or not.
 * See the file meshgems/interrupt.h for more details.
 */
status_t interrupt_cb(integer * interrupt_status, void *user_data)
{

  if (1 /* you want to continue */ ) {
    *interrupt_status = INTERRUPT_CONTINUE;
  } else {
    /* you want to stop the meshing process */
    *interrupt_status = INTERRUPT_STOP;
  }

  return STATUS_OK;
}

/*
 * The following function will be called by MG-PatchSurf message
 * printing and structured error reporting system. See
 * context_set_message_callback (later in this template) for how to
 * set user_data.
 */
status_t message_cb(message_t *msg, void *user_data)
{
  char *desc;
  integer code;
  double per;
  status_t ret;

  ret = STATUS_OK;
  /* You can use the callback to write the message in a defined file */

  /* Get the error number */
  ret = message_get_number(msg, &code);
  if(ret != STATUS_OK)
    return ret;

  if(code == MESHGEMS_CADSURF_CODE(9001)){

    /* get the progress percentage */
    ret = message_get_real_data(msg, 1, 1, &per);
    if(ret != STATUS_OK)
      return ret;
    ret = message_get_description(msg, &desc);
    if(ret != STATUS_OK)
      return ret;

    printf("%s", desc);

  }else{

    ret = message_get_description(msg, &desc);
    if(ret != STATUS_OK)
      return ret;

    printf("MG-PatchSurf message : %s", desc);
  }
  return STATUS_OK;
}

status_t set_patchsurf_parameters(patchsurf_session_t *pss)
{
  status_t ret;

  ret = STATUS_OK;

  /* You can here specify the PatchSurf options, using the function
   * patchsurf_set_param(), see the documentation.
   */

  /* For example */
  ret = patchsurf_set_param(pss, "verbose", "3");
  if (ret != STATUS_OK)
    return ret;

  ret = patchsurf_set_param(pss, "gradation", "1.3");
  if (ret != STATUS_OK)
    return ret;

  /* For a constaint sized mesh of 2% of the geometry */
  ret = patchsurf_set_param(pss, "global_physical_size", "0.02r");
  if (ret != STATUS_OK)
    return ret;

  return ret;
}

/* Parametrisation of a simple planar surface */
status_t patchsurf_default_surface(real uv[2], real xyz[3], real du[3], real dv[3],
				   real duu[3], real duv[3], real dvv[3], void *user_data)
{
  xyz[0] = uv[0];
  xyz[1] = uv[1];
  xyz[2] = 0;

  if(du){
    du[0] = 1;
    du[1] = 0;
    du[2] = 0;
  }
  if(dv){
    dv[0] = 0;
    dv[1] = 1;
    dv[2] = 0;
  }
  if(duu){
    duu[0] = 0;
    duu[1] = 0;
    duu[2] = 0;
  }

  if(duv){
    duv[0] = 0;
    duv[1] = 0;
    duv[2] = 0;
  }
  if(dvv){
    dvv[0] = 0;
    dvv[1] = 0;
    dvv[2] = 0;
  }
  return STATUS_OK;
}

status_t generate_mesh_boundary(context_t *ctx, mesh_t *imsh)
{
  status_t ret;
  patchsurf_session_t *pss;
  integer ne, i;
  mesh_t *msh;

  assert(ctx);
  ret = STATUS_OK;

  /* Set the message callback in the working context */
  ret = context_set_message_callback(ctx, message_cb, 0);
  if(ret != STATUS_OK)
    return ret;

  /* Set the message interrupt in the working context */
  ret = context_set_interrupt_callback(ctx, interrupt_cb, 0);
  if(ret != STATUS_OK)
    return ret;

#ifdef __MESHGEMS_PRIVKEY_H__
  /* If you are an OEM customer for MG-PatchSurf, sign this mesh with
   * your private key (else MG-PatchSurf would reject it) */ 
  ret = meshgems_sign_mesh(imsh);  
  if(ret != STATUS_OK)
    return ret;
#endif

  /* create a patchsurf session (this corresponds to a patchsurf run) */
  pss = patchsurf_session_new(ctx);
  if(!pss)
    return STATUS_NOMEM;

  /* Set the boundary mesh */
  ret = patchsurf_set_boundary_mesh(pss, imsh);
  if(ret != STATUS_OK)
    return ret;

  /* If some mesh edge are internal */
  ret = mesh_get_edge_count(imsh, &ne);
  if(ret != STATUS_OK)
    return ret;

  for(i=1;i<=ne;++i){

    if(0/* the mesh edge is internal */){
      ret = patchsurf_boundary_edge_is_internal(pss, i);
      if(ret != STATUS_OK)
	return ret;
    }

  }

  /* set the parametrisation of the surface */
  /* by default, PatchSurf uses a simple planar parameterisation */
  ret = patchsurf_set_parameterisation(pss, patchsurf_default_surface, NULL);
  if(ret != STATUS_OK)
    return ret;

  /* Set others patchsurf options. For example : */
  ret = set_patchsurf_parameters(pss);
  if(ret != STATUS_OK)
    return ret;
 
  ret = patchsurf_compute_mesh(pss);

  if(ret == STATUS_OK) {
    /* Everything went fine. You can get the resulting mesh */
    ret = patchsurf_get_mesh(pss, &msh);
    if(ret != STATUS_OK)
      return ret;

  }else if(ret == STATUS_WARNING){
    /* Something was not normal but you can still get the resulting mesh */
    /* Warning messages (and data) were sent to the message callback */
    ret = patchsurf_get_mesh(pss, &msh);
    if(ret != STATUS_OK)
      return ret;

  }else{
    /* Their was an error while meshing */
    /* Error/Warning messages (and data) were sent to the message callback */
    /* No mesh will be returned */
    msh = 0;
  }

  if(msh){

    ret = mesh_write_mesh(msh, "mymeshfile.mesh");
    if(ret != STATUS_OK)
      return ret;

    /* then release the mesh (give it back to the patchsurf session) */
    ret = patchsurf_regain_mesh(pss, msh);
    if(ret != STATUS_OK)
      return ret;
  }

  /* Finally clean up everything */
  patchsurf_session_delete(pss);

  return ret;
}

status_t generate_mesh_from_patch_boundary(your_mesh_internal_data_t *mdata)
{
  status_t ret;
  mesh_t *msh;
  context_t *ctx = 0;

  assert(mdata);
  ret = STATUS_OK;

  ctx = context_new();
  if (!ctx)
    return STATUS_NOMEM;

  ret = import_boundary(mdata, ctx, &msh);
  if (ret != STATUS_OK) {
    context_delete(ctx);
    return ret;
  }

  ret = generate_mesh_boundary(ctx, msh);
  if(ret != STATUS_OK)
    return ret;

  mesh_delete(msh);
  context_delete(ctx);

  return ret;
}
