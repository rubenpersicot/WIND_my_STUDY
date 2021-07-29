/*
 * Generic volume mesh generation template.
 * This file describes how to use the MeshGems products (MG-CADSurf, MG-Cleaner and MG-Tetra)
 * to generate a volume mesh from a given meshgems cad_t 
 */

#include <stdio.h>
#include <malloc.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>

#include <meshgems/meshgems.h>
#include <meshgems/cadsurf.h>
#include <meshgems/cleaner.h>
#include <meshgems/tetra.h>


/* FOR OEM customers only, uncomment the following */
/* #include <meshgems_key_xxx.h> */

/* This is the interrupt callback. The products will call this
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
 * The following function will be called by MG-CADSurf message
 * printing and structured error reporting system. See
 * context_set_message_callback (later in this template) for how to
 * set user_data.
 */
status_t cadsurf_message_cb(message_t * msg, void *user_data)
{
  char *desc;
  integer code, id;
  integer n, n_idata;
  double per;
  status_t ret;

  ret = STATUS_OK;
  /* You can use the callback to write the message in a defined file */

  /* Get the error number */
  ret = message_get_number(msg, &code);
  if (ret != STATUS_OK)
    return ret;

  if (code == MESHGEMS_CADSURF_CODE(5341)) {
    /* MG-CADSurf warning : a CAD face contains some adjacent and very close CAD edges */

    /* get the id of the face */
    ret = message_get_integer_data(msg, 1, 1, &id);
    if (ret != STATUS_OK)
      return ret;

    printf("Face %d contains some adjacent and very close CAD edges\n",
           id);

  } else if (code == MESHGEMS_CADSURF_CODE(8001)) {
    /* MG-CADSurf warning : A CAD face cannot be meshed */

    /* get the id of the face */
    ret = message_get_integer_data(msg, 1, 1, &id);
    if (ret != STATUS_OK)
      return ret;

    printf("Face %d cannot be meshed\n", id);

  } else if (code == MESHGEMS_CADSURF_CODE(8002)) {
    /* MG-CADSurf warning : a CAD face was discarded because a correct
       definition could not be recovered */

    /* get the id of the face */
    ret = message_get_integer_data(msg, 1, 1, &id);
    if (ret != STATUS_OK)
      return ret;

    printf("Face %d was removed because of an unrecovable definition\n",
           id);

  } else if (code == MESHGEMS_CADSURF_CODE(8003)) {
    /* MG-CADSurf warning : a CAD face was discarded for opimization purposes */

    /* get the id of the face */
    ret = message_get_integer_data(msg, 1, 1, &id);
    if (ret != STATUS_OK)
      return ret;

    printf("Face %d was optimized out\n", id);

  } else if (code == MESHGEMS_CADSURF_CODE(8041)) {
    /* MG-CADSurf warning : a CAD face was discarded because a correct
       definition could not be recovered */

    /* get the id of the face */
    ret = message_get_integer_data(msg, 1, 1, &id);
    if (ret != STATUS_OK)
      return ret;

    printf("A tiny CAD edge on face with id %d has been removed\n", id);

  } else if (code == MESHGEMS_CADSURF_CODE(8042)) {
    /* MG-CADSurf warning : a CAD face was discarded because a correct
       definition could not be recovered */

    /* get the id of the face */
    ret = message_get_integer_data(msg, 1, 1, &id);
    if (ret != STATUS_OK)
      return ret;

    printf
      ("A tiny CAD edge on face with id %d was left in the CAD as a results of the specified options\n",
       id);

  } else if (code == MESHGEMS_CADSURF_CODE(8004)) {
    /* cadsurf warning : The required discretization of a CAD edge
       cannot be respected */

    /* get the id of the edge entity */
    ret = message_get_integer_data(msg, 1, 1, &id);
    if (ret != STATUS_OK)
      return ret;

    printf("The required discretization of the CAD edge ");
    printf("with id : %d cannot be respected\n", id);

  } else if (code == MESHGEMS_CADSURF_CODE(8005) ||
             code == MESHGEMS_CADSURF_CODE(8006)) {
    /* periodicity warning in MG-CADSurf : an edge periodicty (8006) or a
     * face periodicity (8005) cannot be respected.  See the
     * documentation for a description of the attached data */

    integer nb1, nb2, i;

    /* get the number of integer data in attached with the message */
    ret = message_get_integer_data_count(msg, &n_idata);
    if (ret != STATUS_OK)
      return ret;
    /* enumerate them : */
    /* get the index of the problematic periodicity */
    ret = message_get_integer_data(msg, 1, 1, &n);
    if (ret != STATUS_OK)
      return ret;

    printf("Error for %s periodicity #%d\n",
           (code == 8005) ? "face" : "edge", n);

    /* then get the number of entities in the first set of entities
       defining the faulty periodicity */
    ret = message_get_integer_data(msg, 2, 2, &nb1);
    if (ret != STATUS_OK)
      return ret;

    printf("(");
    /* and enumerate their id */
    for (i = 3; i <= 2 + nb1; i++) {
      ret = message_get_integer_data(msg, i, i, &id);
      if (ret != STATUS_OK)
        return ret;

      printf("%d ", id);
    }
    /* get the number of entities in the second set of entities
       defining the faulty periodicity */
    ret = message_get_integer_data(msg, 3 + nb1, 3 + nb1, &nb2);
    if (ret != STATUS_OK)
      return ret;

    printf(") <-----> (");
    /* and enumerate their id */
    for (i = 4 + nb1; i <= n_idata; i++) {
      ret = message_get_integer_data(msg, i, i, &id);
      if (ret != STATUS_OK)
        return ret;

      printf("%d ", id);
    }
    printf(")\n");

  } else if (code == MESHGEMS_CADSURF_CODE(9001)) {
    /* get the progress percentage */
    ret = message_get_real_data(msg, 1, 1, &per);
    if (ret != STATUS_OK)
      return ret;
    ret = message_get_description(msg, &desc);
    if (ret != STATUS_OK)
      return ret;

    printf("%s", desc);

  } else {
    ret = message_get_description(msg, &desc);
    if (ret != STATUS_OK)
      return ret;

    printf("MG-CADSurf message : %s", desc);
  }

  return STATUS_OK;
}

status_t set_cadsurf_parameters(cadsurf_session_t * css,
                                integer discrete_cad)
{
  status_t ret;
  ret = STATUS_OK;

  /* You can here specify the MG-CADSurf options, using the function
   * cadsurf_set_param(), see the documentation.
   */

  /* Please note that the options tags does not have
   * the same default value in MG-Demo and in MG-CADSurf.
   */

  /* For example */
  ret = cadsurf_set_param(css, "verbose", "3");
  if (ret != STATUS_OK)
    return ret;

  ret = cadsurf_set_param(css, "physical_size_mode", "global");
  if (ret != STATUS_OK)
    return ret;

  ret = cadsurf_set_param(css, "geometric_size_mode", "global");
  if (ret != STATUS_OK)
    return ret;

  ret = cadsurf_set_param(css, "global_physical_size", "0.07r");
  if (ret != STATUS_OK)
    return ret;

  ret = cadsurf_set_param(css, "geometric_approximation_angle", "17");
  if (ret != STATUS_OK)
    return ret;

  ret = cadsurf_set_param(css, "min_size", "0.003r");
  if (ret != STATUS_OK)
    return ret;

  ret = cadsurf_set_param(css, "gradation", "1.3");
  if (ret != STATUS_OK)
    return ret;

  ret = cadsurf_set_param(css, "tags", "respect");
  if (ret != STATUS_OK)
    return ret;

  ret = cadsurf_set_param(css, "remove_tiny_edges", "no");
  if (ret != STATUS_OK)
    return ret;

  ret = cadsurf_set_param(css, "force_bad_surface_element_removal", "no");
  if (ret != STATUS_OK)
    return ret;

  /* These two options can be set to compute the whole topology from scratch. If the input topology is already 
   * correct and complete, it is possible to keep it by setting the following options to "no" 
   */
 
  ret = cadsurf_set_param(css, "discard_input_topology", "yes");
  if (ret != STATUS_OK)
     return ret;
   
  ret = cadsurf_set_param(css, "process_3d_topology", "yes");
  if (ret != STATUS_OK)
     return ret;

  return ret;
}


status_t set_cadsurf_smaller_parameters(cadsurf_session_t * css,
					integer discrete_cad)
{
  status_t ret;

  /* You can here specify the MG-CADSurf options, using the function
   * cadsurf_set_param(), see the documentation.
   */

  /* Please note that the options tags does not have
   * the same default value in MG-Demo and in MG-CADSurf.
   */

  /* For example */
  ret = cadsurf_set_param(css, "verbose", "3");
  if (ret != STATUS_OK)
    return ret;

  ret = cadsurf_set_param(css, "geometric_size_mode", "global");
  if (ret != STATUS_OK)
    return ret;

  ret = cadsurf_set_param(css, "geometric_approximation_angle", "8");
  if (ret != STATUS_OK)
    return ret;

  ret = cadsurf_set_param(css, "max_size", "0.05r");
  if (ret != STATUS_OK)
    return ret;

  ret = cadsurf_set_param(css, "correct_surface_intersections", "no");
  if (ret != STATUS_OK)
    return ret;

  ret = cadsurf_set_param(css, "tags", "respect");
  if (ret != STATUS_OK)
    return ret;

  ret = cadsurf_set_param(css, "remove_tiny_edges", "no");
  if (ret != STATUS_OK)
    return ret;

  ret = cadsurf_set_param(css, "force_bad_surface_element_removal", "no");
  if (ret != STATUS_OK)
    return ret;


 /* These two options can be set to compute the whole topology from scratch. If the input topology is already 
  * correct and complete, it is possible to keep it by setting the following options to "no" 
  */

  ret = cadsurf_set_param(css, "discard_input_topology", "yes");
  if (ret != STATUS_OK)
      return ret;

  ret = cadsurf_set_param(css, "process_3d_topology", "yes");
  if (ret != STATUS_OK)
     return ret;

  return ret;
}

/* Macros we will call to cleanly return from the functions in case of failure */
#define RETURN_WITH_MESSAGE_CADSURF(_ret, _msg) do{	\
    fprintf(stderr,"%s\n",_msg);			\
    if(css) cadsurf_session_delete(css);		\
    return _ret;					\
  }while(0);

#define RETURN_WITH_MESSAGE_CLEANER(_ret, _msg) do{	\
    fprintf(stderr,"%s\n",_msg);			\
    if(mcs) cleaner_session_delete(mcs);		\
    return _ret;					\
  }while(0);

#define RETURN_WITH_MESSAGE_TETRA(_ret, _msg) do{	\
    fprintf(stderr,"%s\n",_msg);			\
    if(tms) tetra_session_delete(tms);			\
    return _ret;					\
  }while(0);


status_t generate_cadsurf_mesh(context_t * ctx, cad_t * c, mesh_t *imsh, integer smaller_sizes, mesh_t **rmsh)
{
  status_t ret;

  assert(ctx);
  ret = STATUS_OK;
 
  /* Set the message callback in the working context */
  ret = context_set_message_callback(ctx, cadsurf_message_cb, 0);
  if (ret != STATUS_OK)
    return ret;

  /* Set the message interrupt in the working context */
  ret = context_set_interrupt_callback(ctx, interrupt_cb, 0);
  if (ret != STATUS_OK)
    return ret;

  /* The use of the CAD preprocessor of MG-CADSurf is strongly recommended with all CAD kernel, and 
     mandatory for all of them but OpenCASCADE */

#ifdef __MESHGEMS_PRIVKEY_H__
  /* If you are an OEM customer for MG-CADSurf, sign this CAD object with
   * your private key (else MG-CADSurf would reject it) */
  ret = meshgems_sign_cad(c);
  if (ret != STATUS_OK)
    return ret;
#endif

  /* create a MG-CADSurf session (this corresponds to a MG-CADSurf run) */
  cadsurf_session_t *css = cadsurf_session_new(ctx);
  if (!css)
    return STATUS_NOMEM;

  if (imsh) {
    /* Give the mesh object to the current MG-CADSurf session */
    ret = cadsurf_set_mesh(css, imsh);
    if (ret != STATUS_OK)
      RETURN_WITH_MESSAGE_CADSURF(ret, "unable to set input surface mesh");

  } else {
    /* Give the CAD object to the current MG-CADSurf session */
    ret = cadsurf_set_cad(css, c);
    if (ret != STATUS_OK)
      RETURN_WITH_MESSAGE_CADSURF(ret, "unable to set input geometry");
  }

  /* Set others MG-CADSurf options. For example : */
  if (imsh) {
    ret = set_cadsurf_parameters(css, 1);
    if (ret != STATUS_OK)
      RETURN_WITH_MESSAGE_CADSURF(ret, "unable to set parameters");
  } else {
    if(smaller_sizes){
      ret = set_cadsurf_smaller_parameters(css, 0);
      if(ret!=STATUS_OK)
    	RETURN_WITH_MESSAGE_CADSURF(ret, "unable to set parameters");
    }else{
      ret = set_cadsurf_parameters(css, 0);
      if (ret != STATUS_OK)
	RETURN_WITH_MESSAGE_CADSURF(ret, "unable to set parameters");
    }
  }
 
  /* Mesh the CAD with these options */
  ret = cadsurf_compute_mesh(css);

  mesh_t *msh;
  if (ret == STATUS_OK) {
    /* Everything went fine. You can get the resulting mesh */
    ret = cadsurf_get_mesh(css, &msh);
    if (ret != STATUS_OK)
      RETURN_WITH_MESSAGE_CADSURF(ret, "unable to get the result mesh ");
  
  } else if (ret == STATUS_WARNING) {
    /* Something was not normal but you can still get the resulting mesh */
    /* Warning messages (and data) were sent to the message callback */
    ret = cadsurf_get_mesh(css, &msh);
    if (ret != STATUS_OK)
      RETURN_WITH_MESSAGE_CADSURF(ret, "unable to get the result mesh ");

  } else {
    /* Their was an error while meshing */
    /* Error/Warning messages (and data) were sent to the message callback */
    /* No mesh will be returned */
    msh = 0;
  }

  if (msh) {

    /* /\* You can also directly write a .mesh (for visualization with medit */
    /*  * software for example) file from this mesh */
    /*  *\/ */
    /* ret = mesh_write_mesh(msh, "mymeshfile.mesh"); */
    /* if (ret != STATUS_OK) */
    /*   return ret; */
    *rmsh = meshgems_mesh_new_in_memory_copy(msh);

    /* then release the mesh (give it back to the MG-CADSurf session) */
    ret = cadsurf_regain_mesh(css, msh);
    if (ret != STATUS_OK)
      RETURN_WITH_MESSAGE_CADSURF(ret, "internal error ");
  }
 
  /* Finally clean up everything */
  cadsurf_session_delete(css);

  return ret;
}

/**
 * This is the message callback function that MG-Cleaner will call when
 * it wants to send a message to the caller
 * see meshgems/message.h for more details.
 *
 * @param[in] msg       : the message
 * @param[in] user_data : a user pointer.
 * @return an error code
 */
status_t cleaner_message_cb(message_t * msg, void *user_data)
{
  char *desc;
  integer e;
  status_t ret;

  ret = message_get_description(msg, &desc);
  if (ret != STATUS_OK) {
    printf("internal error");
    return ret;
  }

  ret = message_get_number(msg, &e);
  if (ret != STATUS_OK) {
    printf("internal error");
    return ret;
  }

  if (e == 0) {
    /* this is an information */
    printf("INFO : %s", desc);
  }

  if (e < 0) {
    printf("ERROR : %s", desc);
  }

  return STATUS_OK;
}


status_t set_cleaner_parameters(cleaner_session_t *mcs)
{
  status_t ret;
  /* You can here specify the MG-Cleaner options, using the API function
   * meshgems_cleaner_set_param().
   * For example : 
   */

  /* This option changes the verbosity level of MG-Cleaner, between 1 and
   * 10. The higher it is, the more messages Cleaner will send
   * through the message callback. Default is 3.
   */
  ret = meshgems_cleaner_set_param(mcs, "verbose", "3");
  if (ret != STATUS_OK)
    return ret;

  /*
   * Set the surface size threshold below which holes are filled.
   * Default is not to fill holes.
   */
  ret = meshgems_cleaner_set_param(mcs, "min_hole_size", "0.1r");
  if (ret != STATUS_OK)
    return ret;

  ret = meshgems_cleaner_set_param(mcs, "max_elapsed_time", "300");
  if (ret != STATUS_OK)
    return ret;

  return ret;

}

status_t generate_cleaner_mesh(context_t *ctx, mesh_t *smsh, mesh_t **rmsh){

  status_t ret;
  mesh_t *cleanermsh;

  assert(ctx);

  /*
   * Set the message callback for our context and create the mesh accessor.
   */
  ret = context_set_message_callback(ctx, cleaner_message_cb, 0);
  if (ret != STATUS_OK){
    printf("internal error \n");
    return ret;
  }

  /* Create the MG-Cleaner session */
  meshgems_cleaner_session_t *mcs = meshgems_cleaner_session_new(ctx);
  if (!mcs)
    RETURN_WITH_MESSAGE_CLEANER(STATUS_NOMEM, "unable to create a new cleaner session");

  ret = STATUS_OK;
  cleanermsh = NULL;

  /*
   * Set the input working surface for this MG-Cleaner session
   */
  ret = meshgems_cleaner_set_surface_mesh(mcs, smsh);
  if (ret != STATUS_OK)
    RETURN_WITH_MESSAGE_CLEANER(ret, "unable to set surface mesh");

  /* 
   * You can here specify the MG-Cleaner options, using the function
   * cleaner_set_param(), see the documentation.
   */
  ret = set_cleaner_parameters(mcs);
  if(ret!=STATUS_OK)
    RETURN_WITH_MESSAGE_CLEANER(ret, "internal error");

  /* 
   * Analyses and fixes mesh with a cleaning procedure.
   * Does not write diagnostics into the output file.
   */
  ret = meshgems_cleaner_fix(mcs);
  if (ret != STATUS_OK)
    RETURN_WITH_MESSAGE_CLEANER(ret, "internal error");

  /*
   * Mesh generation is completed.
   * Get the generated mesh. This output mesh belongs to the
   * cleaner_session. Thus the user does not have to destroy it
   * afterwards.
   */
  ret = meshgems_cleaner_get_mesh(mcs, &cleanermsh);
  if (ret != STATUS_OK)
    RETURN_WITH_MESSAGE_CLEANER(ret, "unable to get resulting mesh");

  ret = mesh_write_mesh(cleanermsh, "cleaner.mesh");
  if (ret != STATUS_OK)
    return ret;
  
  /*
   * We are done, give the mesh back to the session and clean up 
   everything.
  */
  if(cleanermsh){
    *rmsh = meshgems_mesh_new_in_memory_copy(cleanermsh);

    meshgems_cleaner_regain_mesh(mcs, cleanermsh);
  }
  /*
   * We are done with the session, delete it.
   */
  meshgems_cleaner_session_delete(mcs);

  return ret;
}

/**
 * This is the message callback function that MG-Tetra will call when
 * it wants to send a message to the caller
 * see meshgems/message.h for more details.
 *
 * @param[in] msg       : the message
 * @param[in] user_data : a user pointer.
 * @return an error code
 */
status_t tetra_message_cb(message_t * msg, void *user_data)
{
  char *desc;
  integer e, ibuff[6];
  real rbuff[3];

  message_get_description(msg, &desc);
  message_get_number(msg, &e);

  if (e == MESHGEMS_TETRA_CODE(-5150)) {
    /* This is the error 5150 related to point/face intersection.
     * Get the associated integer data [1..4]
     */
    message_get_integer_data(msg, 1, 4, ibuff);
    printf("Point/face intersection : %i in %i %i %i\n",
           ibuff[0], ibuff[1], ibuff[2], ibuff[3]);
  } else if (e == MESHGEMS_TETRA_CODE(-5120)) {
    /* This is the error 5120 related to edge/face intersection.
     * Get the associated integer data [1..5]
     */
    message_get_integer_data(msg, 1, 5, ibuff);
    printf("Edge/face intersection : %i %i intersects %i %i %i\n",
           ibuff[0], ibuff[1], ibuff[2], ibuff[3], ibuff[4]);

  } else if (e == MESHGEMS_TETRA_CODE(-5110)) {
    /* This is the error 5110 related to edge/edge intersection.
     * Get the associated integer data [1..4]
     */
    message_get_integer_data(msg, 1, 4, ibuff);
    printf("Edge/edge intersection : %i %i intersects %i %i \n",
           ibuff[0], ibuff[1], ibuff[2], ibuff[3]);
  } else if (e == MESHGEMS_TETRA_CODE(-5505)) {
    /* This is the error 5505 related to face with small inner radius.
     * Get the associated integer data [1..4]
     * and real data [1..1]
     */
    message_get_integer_data(msg, 1, 4, ibuff);
    message_get_real_data(msg, 1, 1, rbuff);
    printf("Face %i : (%i, %i, %i) with small inradius : %lf \n",
           ibuff[0], ibuff[1], ibuff[2], ibuff[3], rbuff[0]);
  } else if (e == MESHGEMS_TETRA_CODE(8441)) {
    /* This is the information 8441 related to unrecovered edges.
     * Get the associated integer data [1..2]
     */
    message_get_integer_data(msg, 1, 2, ibuff);
    printf("Missing edge : %i %i\n", ibuff[0], ibuff[1]);
  } else if (e == MESHGEMS_TETRA_CODE(8423)) {
    /* This is the information 8423 related to unrecovered faces.
     * Get the associated integer data [1..3]
     */
    message_get_integer_data(msg, 1, 3, ibuff);
    printf("Missing face : %i %i %i\n", ibuff[0], ibuff[1], ibuff[2]);
  } else if (e == MESHGEMS_TETRA_CODE(5200)) {
    /* This is the information 5200 related to duplicate faces.
     * Get the associated integer data [1..3]
     */
    message_get_integer_data(msg, 1, 3, ibuff);
    printf("Warning : Found duplicate face : %i %i %i \n", ibuff[0],
           ibuff[1], ibuff[2]);
  } else {
    /* No specific handler for this message. Just print its description */
    printf("Message (%i) : %s", e, desc);
  }

  return STATUS_OK;
}


status_t set_tetra_parameters(tetra_session_t * tms)
{
  status_t ret;

  /* You can here specify the MG-Tetra options, using the API function
   * tetra_set_param().
   * For example : 
   */

  /* This option changes the verbosity level of MG-Tetra, between 0 and
   * 10. The higher it is, the more messages Tetra will send
   * through the message callback. Default is 3.
   */
  ret = tetra_set_param(tms, "verbose", "3");
  if (ret != STATUS_OK)
    return ret;

  /* Set this parameter to "all" if you want all connex components to be
   * meshed or to "outside_components" if you only want the main one.
   * default is the main one
   */
  ret = tetra_set_param(tms, "components", "all");
  if (ret != STATUS_OK)
    return ret;

  /* Setting this paramater to "safe" leads to the try of various methods
     for boundary regeneration as long as the regeneration phase fails
   */
  ret = tetra_set_param(tms, "boundary_regeneration", "safe");
  if (ret != STATUS_OK)
    return ret;

  return ret;
}

status_t generate_tetra_mesh(context_t *ctx, mesh_t *smsh, mesh_t **rmsh){

  status_t ret;
  meshgems_tetra_session_t *tms;
  mesh_t *tetramsh;
  assert(ctx);
  assert(smsh);

  ret = STATUS_OK;
  tetramsh = NULL;

  /*
   * Set the message callback for our context.
   */
  ret = context_set_message_callback(ctx, tetra_message_cb, 0);
  if (ret != STATUS_OK){
    printf("internal error");
    return ret;
  }
   
  /*
   * Create a MG-Tetra session
   */
  tms = meshgems_tetra_session_new(ctx);
  if(!tms){
    printf("unable to create a new tetra session");
    return STATUS_NOMEM;
  }

  /* 
   * Starting from a surface mesh.
   */
  ret = meshgems_tetra_set_surface_mesh(tms, smsh);
  if (ret != STATUS_OK)
    RETURN_WITH_MESSAGE_TETRA(ret, "unable to set surface mesh");
   
  ret = set_tetra_parameters(tms);
  if (ret != STATUS_OK)
    RETURN_WITH_MESSAGE_TETRA(ret, "unable to set tetra paramters");

  /* Build the volume mesh */
  ret = meshgems_tetra_compute_mesh(tms);
  if (ret != STATUS_OK)
    RETURN_WITH_MESSAGE_TETRA(ret, "Unable to build the volume mesh");
  
  /*
   * Mesh generation is completed. Get the generated volume
   * mesh. This output mesh belongs to the tetra_session. Thus the
   * user does not have to delete it afterwards.
   */
  ret = meshgems_tetra_get_mesh(tms, &tetramsh);
  if(ret != STATUS_OK)
    RETURN_WITH_MESSAGE_TETRA(ret, "unable to get resulting mesh");

  /*
   * We are done, give the volume mesh back to the session and clean up everything.
   */
  if(tetramsh){
    *rmsh = meshgems_mesh_new_in_memory_copy(tetramsh);

    /*release it */
    meshgems_tetra_regain_mesh(tms, tetramsh);
  }

  meshgems_tetra_session_delete(tms);
   
  return ret;
}

void mesh_deletion(mesh_t *smsh, mesh_t *cmsh, mesh_t *tmsh){
 
  if(smsh){
    mesh_delete(smsh);
    smsh = NULL;
  }
    
  if(cmsh){
    mesh_delete(cmsh);
    cmsh = NULL;
  }
    
  if(tmsh){
    mesh_delete(tmsh);
    tmsh = NULL;
  }
}
/*
 * MeshGems workflow to compute a volume mesh from a CAD object
 * First: we generate a surface mesh with MG-CADSurf, then we compute the volume mesh using MG-Tetra
 * If it does not work, we compute a more precise mesh from the CAD using MG-CADSurf (geometric options, no intersection correction)
 * Then, we use: MG-Cleaner, MG-CADSurf discrete and MG-Tetra iteratively (until 3 iterations) to get the volume mesh.
 * (At the third iteration, we rather use the association of MG-Cleaner, MG-CADSurf, MG-Cleaner and MG-Tetra)
 */
status_t generate_mesh(context_t *ctx, cad_t *c)
{
  status_t ret;
  mesh_t *smsh = NULL;
  mesh_t *tmsh = NULL;
  mesh_t *cmsh = NULL;
  integer niter, niter_max;


  ret = STATUS_OK;
  niter = 0;
  niter_max = 3;

#ifdef __MESHGEMS_PRIVKEY_H__
  /* If you are an OEM customer for MG-CADSurf, sign this CAD object with
   * your private key (else MG-CADSurf would reject it) */ 
  ret = meshgems_sign_cad(c);  
  if(ret != STATUS_OK)
    return ret;
#endif

  /* Creation of a surfacic mesh from the input geometry with MG-CADSurf */
  ret = generate_cadsurf_mesh(ctx, c, NULL, 0, &smsh);
  if(ret!=STATUS_OK){
    mesh_deletion(smsh, NULL, NULL);
    context_delete(ctx);
    return ret;
  }
 
  /* Creation of a volume mesh from the surfacic mesh using MG-Tetra */
  ret = generate_tetra_mesh(ctx, smsh, &tmsh);
  if(!tmsh){
    mesh_deletion(smsh, NULL, NULL);
    /* Hard case: No volume mesh after the first try. We compute a more precise mesh from the CAD using MG-CADSurf */
    ret = generate_cadsurf_mesh(ctx, c, NULL, 1, &smsh);
    if(ret!=STATUS_OK){
      mesh_deletion(smsh, NULL, NULL);
      context_delete(ctx);
      return ret;
    }
  }

  /* Hard case: 
   * Then, we try to clean the surfacic mesh with MG-Cleaner,
   * before remeshing with MG-CADSurf discrete until getting a volume mesh with MG-Tetra
   */
  while(!tmsh && niter<niter_max){
    ret = generate_cleaner_mesh(ctx, smsh, &cmsh);
    if(ret!=STATUS_OK){
      mesh_deletion(smsh, cmsh, tmsh);
      context_delete(ctx);
      return ret;
    }
  
    mesh_deletion(smsh, NULL, NULL);
    ret = generate_cadsurf_mesh(ctx, NULL, cmsh, 0, &smsh);
    if(ret!=STATUS_OK){
      mesh_deletion(smsh, cmsh, tmsh);
      context_delete(ctx);
      return ret;
    }
   
    if(niter == niter_max-1){
      mesh_deletion(NULL, cmsh, NULL);
      ret = generate_cleaner_mesh(ctx, smsh, &cmsh);
      if(ret!=STATUS_OK){
	context_delete(ctx);
        mesh_deletion(smsh, cmsh, tmsh);
        return ret;
      }
      mesh_deletion(smsh, NULL, NULL);
      smsh = cmsh;
      cmsh = NULL;
    }

    ret = generate_tetra_mesh(ctx, smsh, &tmsh);
    if(ret!=STATUS_OK){
      if(niter<(niter_max-1)){
        mesh_deletion(NULL, cmsh, NULL);
	ret = STATUS_OK;
      }else{
	mesh_deletion(smsh, cmsh, tmsh);
	context_delete(ctx);
	return ret;
      }
    }
    niter+=1;
  }

  if(tmsh){
    mesh_write_mesh(tmsh,"tetra.mesh");
  }
	   
  mesh_deletion(smsh, cmsh, tmsh);
  context_delete(ctx);
  return ret;
}
