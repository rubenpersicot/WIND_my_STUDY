#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>

#include <meshgems/meshgems.h>
#include <meshgems/hybrid_cfd.h>
#include <meshgems/hybrid_cfd_short_names.h>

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

status_t create_mesh_for_this_subdomain(mesh_t *input_mesh, integer seed_type,
        integer seed_idx, integer seed_orientation, integer tag, char *outfile_name){
    status_t status = STATUS_OK;

    context_t *ctx = NULL;
    hybrid_cfd_session_t *hs = NULL;
    mesh_t *output_mesh = NULL;

    hybrid_cfd_size_specification_t *size_specification = NULL;

    assert(input_mesh);
    assert(outfile_name);

    fprintf(stdout, "Create mesh for seed (%d, %d, %d) on tag %d\n",
            seed_type, seed_idx, seed_orientation, tag);

    ctx = context_new();
    if(!ctx){
        fprintf(stderr, "failed to create new context\n");
        status = STATUS_ERROR;
        goto out;
    }

    hs = hybrid_cfd_session_new(ctx);
    if(!hs)
        goto out;

    status = hybrid_cfd_set_input_mesh(hs, input_mesh);
    if(status != STATUS_OK)
        goto out;

    status = hybrid_cfd_set_param(hs, "verbose", "5");
    if(status != STATUS_OK)
        goto out;
    status = hybrid_cfd_set_param(hs, "gradation", "1.3");
    if(status != STATUS_OK)
        goto out;
    status = hybrid_cfd_set_param(hs, "metric", "anisotropic");
    if(status != STATUS_OK)
        goto out;
    status = hybrid_cfd_set_param(hs, "metric_propagation", "toward_isotropic");
    if(status != STATUS_OK)
        goto out;

    size_specification = hybrid_cfd_size_specification_new(ctx);
    if(!size_specification){
        fprintf(stderr, "failed to create a size_specification\n");
        goto out;
    }

    status = hybrid_cfd_size_specification_add_boundary_layer_geometric_constraint_on_subdomain(size_specification,
            0.2, 1.1, 1.3, 3, 3, 1, seed_type, seed_idx, seed_orientation);
    if(status != STATUS_OK){
        fprintf(stderr, "failed to add subdomain constraint in the size specification\n");
        goto out;
    }

    status = hybrid_cfd_set_size_specification(hs, size_specification);
    if(status != STATUS_OK){
        fprintf(stderr, "failed to set the size_specification to hybrid_cfd session\n");
        goto out;
    }

    status = hybrid_cfd_mesh(hs);
    if(status != STATUS_OK){
        fprintf(stderr, "failed to compute volume mesh\n");
        goto out;
    }

    status = hybrid_cfd_get_mesh(hs, &output_mesh);
    if(status != STATUS_OK){
        fprintf(stderr, "failed to get output volume mesh from Hybrid_CFD\n");
        goto out;
    }

    fprintf(stdout, "writing output mesh file : %s\n", outfile_name);
    status = mesh_write_mesh(output_mesh, outfile_name);
    if(status != STATUS_OK){
        fprintf(stderr, "failed to write the output volume mesh file : %s\n", outfile_name);
        goto out;
    }

    status = hybrid_cfd_regain_mesh(hs, output_mesh);
    if(status != STATUS_OK){
        fprintf(stderr, "failed to regain volume mesh\n");
        goto out;
    }

    out:

    hybrid_cfd_size_specification_delete(size_specification);
    hybrid_cfd_session_delete(hs);
    context_delete(ctx);

    return status;
}

int main(int argc, char *argv[]){
    status_t status = STATUS_OK;

    char *filenameIn = NULL;

    context_t *ctx = NULL;
    mesh_t *input_mesh = NULL;

    integer itri = 0;
    integer n_tri = 0;

    integer *l_tag = NULL;
    integer n_tag = 0;

    if(argc > 1)
        filenameIn = strdup(argv[1]);
    if(!filenameIn){
        fprintf(stderr, "missing input mesh file\n");
        goto out;
    }

    /*
     * Create context and read input mesh file.
     */

    l_tag = (integer*)malloc(sizeof(integer));
    if(!l_tag){
        status = STATUS_NOMEM;
        goto out;
    }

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

    status = mesh_get_triangle_count(input_mesh, &n_tri);
    if(status != STATUS_OK)
        goto out;
    for(itri=1;itri<=n_tri;itri++){
        integer tag = 0;
        integer itag = 0;
        integer *buffer = NULL;
        char name[255] = {0};
        status = mesh_get_triangle_tag(input_mesh, itri, &tag);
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
        sprintf(name, "out_%d_positive.mesh", n_tag);
        status = create_mesh_for_this_subdomain(input_mesh, MESH_ELEMENT_TYPE_TRIA,
                itri, MESH_ORIENTATION_FORWARD, tag, name);
        if(status != STATUS_OK)
            goto out;
        sprintf(name, "out_%d_negative.mesh", n_tag);
        status = create_mesh_for_this_subdomain(input_mesh, MESH_ELEMENT_TYPE_TRIA,
                itri, MESH_ORIENTATION_REVERSE, tag, name);
        if(status != STATUS_OK)
            goto out;
        next_tag:;
    }

    out:

    if(filenameIn)
        free(filenameIn);

    if(l_tag)
        free(l_tag);

    mesh_delete(input_mesh);
    context_delete(ctx);

    return 0;
}
