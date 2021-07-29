#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>

#include <meshgems/meshgems.h>
#include <meshgems/hybrid_cfd.h>
#include <meshgems/hybrid_cfd_short_names.h>

#define OUTPUT_FILENAME "out.mesh"

meshgems_status_t my_message_cb(message_t * msg, void *user_data){
	status_t status = STATUS_OK;
	char * desc = NULL;
	integer e = 0;
	
	assert(msg);
	
	status = message_get_description(msg, &desc);
	if(status != STATUS_OK){
		fprintf(stderr, "internal error\n");
		goto out;
	}
	
	status = message_get_number(msg, &e);
	if(status != STATUS_OK){
		fprintf(stderr, "internal error\n");
		goto out;
	}
	
	if(e == 0)
		fprintf(stdout, "%s", desc);
	else if(e > 0)
		fprintf(stdout, "INFORMATION %i : %s", e, desc);
	else
		fprintf(stderr, "ERROR %i: %s", e, desc);
	
	out:
	
	return status;
}

status_t set_general_parameters(hybrid_cfd_session_t *hs){
    status_t status = STATUS_OK;

    assert(hs);

    status = hybrid_cfd_set_param(hs, "verbose", "5");
    if(status != STATUS_OK)
        goto out;
    status = hybrid_cfd_set_param(hs, "gradation", "1.5");
    if(status != STATUS_OK)
        goto out;

    out:

    return status;
}

status_t set_mandatory_parameters_for_boundary_layers(hybrid_cfd_session_t *hs){
	status_t status = STATUS_OK;

	assert(hs);

	status = hybrid_cfd_set_param(hs, "metric", "anisotropic");
	if(status != STATUS_OK)
	    goto out;
	status = hybrid_cfd_set_param(hs, "metric_propagation", "toward_isotropic");
	if(status != STATUS_OK)
	    goto out;

	out:

	return status;
}

status_t set_boundary_layers_parameters_with_size_specification(mesh_t *mesh,
        hybrid_cfd_size_specification_t *size_specification){
	status_t status = STATUS_OK;

	integer itri = 0;
	integer n_tri = 0;

	integer *l_tag = NULL;
	integer n_tag = 0;
	
	assert(mesh);
	assert(size_specification);

	l_tag = (integer*)malloc(sizeof(integer));
	if(!l_tag){
	    status = STATUS_NOMEM;
	    goto out;
	}

	status = mesh_get_triangle_count(mesh, &n_tri);
	if(status != STATUS_OK)
	    goto out;
	for(itri=1;itri<=n_tri;itri++){
		integer tag = 0;
		integer itag = 0;
		integer *buffer = NULL;

		status = mesh_get_triangle_tag(mesh, itri, &tag);
		if(status != STATUS_OK)
			goto out;

		for(itag=0;itag<n_tag;itag++){
			if(tag == l_tag[itag])
				goto next_tag;
		}

		buffer = (integer*)realloc(l_tag, (n_tag+1)*sizeof(integer));
		if(!buffer){
		    status = STATUS_NOMEM;
		    goto out;
		}
		l_tag = buffer;
		l_tag[n_tag] = tag;
		n_tag++;

		fprintf(stdout, "create boundary_layers on tag <%d>\n", tag);

		status = hybrid_cfd_size_specification_add_boundary_layer_geometric_constraint_on_face_tag(size_specification,
		        0.1, 1.1, 1.3, 3, 0, 1, tag);
		if(status != STATUS_OK)
			return status;
		
		next_tag:;
	}

	out:
	
	if(l_tag)
		free(l_tag);

	return status;
}

int main(int argc, char *argv[]){
	status_t status = STATUS_OK;

	char *filenameIn = NULL;

	context_t *ctx = NULL;
	hybrid_cfd_session_t *hs = NULL;

	mesh_t *input_mesh = NULL;
	mesh_t *output_mesh = NULL;

	hybrid_cfd_size_specification_t *size_specification = NULL;

	if(argc > 1)
	    filenameIn = strdup(argv[1]);
	if(!filenameIn){
	    fprintf(stderr, "missing input mesh file\n");
	    goto out;
	}

	/*
	 * Create context and read input mesh file.
	 */

	ctx = context_new();
	if(!ctx)
	    goto out;

	status = context_set_message_callback(ctx, my_message_cb, 0);
	if(status != STATUS_OK)
	    goto out;

	input_mesh = meshgems_mesh_new_read_mesh(ctx, filenameIn);
	if(!input_mesh){
	    fprintf(stderr, "failed to read input mesh file\n");
	    goto out;
	}

	/*
	 * Create Hybrid_CFD session and give some parameters.
	 */

	hs = hybrid_cfd_session_new(ctx);
	if(!hs)
		goto out;

	status = hybrid_cfd_set_input_mesh(hs, input_mesh);
	if(status != STATUS_OK)
		goto out;

	status = set_general_parameters(hs);
	if(status != STATUS_OK)
	    goto out;

	status = set_mandatory_parameters_for_boundary_layers(hs);
	if(status != STATUS_OK)
	    goto out;

	/*
	 * Create and give to Hybrid_CFD the size_specification for boundary layers.
	 */

	size_specification = hybrid_cfd_size_specification_new(ctx);
	if(!size_specification){
	    fprintf(stderr, "failed to create a size_specification\n");
	    goto out;
	}

	status = set_boundary_layers_parameters_with_size_specification(input_mesh, size_specification);
	if(status != STATUS_OK){
	    fprintf(stderr, "failed to add constraints in the size specification\n");
		goto out;
	}

	status = hybrid_cfd_set_size_specification(hs, size_specification);
	if(status != STATUS_OK){
		fprintf(stderr, "failed to set the size_specification to hybrid_cfd session\n");
		goto out;
	}

	/*
	 * Compute the mesh with Hybrid_CFD.
	 */

	status = hybrid_cfd_mesh(hs);
	if(status != STATUS_OK){
		fprintf(stderr, "failed to compute volume mesh\n");
		goto out;
	}

	/*
	 * Get the mesh and write it in a "out.mesh" file.
	 */

	status = hybrid_cfd_get_mesh(hs, &output_mesh);
	if(status != STATUS_OK){
		fprintf(stderr, "failed to get output volume mesh from Hybrid_CFD\n");
		goto out;
	}
	
	fprintf(stdout, "writing output mesh file : %s\n", OUTPUT_FILENAME);
	status = mesh_write_mesh(output_mesh, OUTPUT_FILENAME);
	if(status != STATUS_OK){
	    fprintf(stderr, "failed to write the output volume mesh file : %s\n", OUTPUT_FILENAME);
		goto out;
	}

	status = hybrid_cfd_regain_mesh(hs, output_mesh);
	if(status != STATUS_OK){
	    fprintf(stderr, "failed to regain volume mesh\n");
	    goto out;
	}

	out:

	if(filenameIn)
		free(filenameIn);

	hybrid_cfd_size_specification_delete(size_specification);

	hybrid_cfd_session_delete(hs);
	mesh_delete(input_mesh);
	context_delete(ctx);

	return 0;
}
