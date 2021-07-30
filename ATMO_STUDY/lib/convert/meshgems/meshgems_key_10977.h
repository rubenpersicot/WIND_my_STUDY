/*
 * Key for MeshGems version 2.13
 * - generated with version 2.13
 * - Date: Thu, 15 Jul 2021 11:58:02 +0000
 */

#ifndef __MESHGEMS_PRIVKEY_H__
#define __MESHGEMS_PRIVKEY_H__

#include <stdlib.h>

/* The inline keyword may not be available if the compiler does not
 * conform to ANSI C99 standard. Try to identify the language/compiler and
 * if necessary use a workaround. If we do not not know the compiler, we
 * remove the inline keyword. It may lead to a warning about unused static function. 
 */

#ifndef __cplusplus
#ifdef  __GNUC__ 
/* inline keyword is defined */
#else /* __GNUC__ */
#ifdef _MSC_VER
/* with visual studio C compiler, inline keyword does not exist but __inline does */
#ifndef inline
#define inline __inline
#define MESHGEMS_INLINE_DEFINED
#endif /* inline */
#else /* _MSC_VER */
/* unknown compiler. Remove the inline keyword. 
   It may lead to a warning about unused static function */
#ifndef inline
#define inline
#define MESHGEMS_INLINE_DEFINED
#endif /* inline */
#endif /* _MSC_VER */
#endif /* __GNUC__ */
#endif /* __cplusplus */

/* 10977 */
/* expiration date : 31/01/2022 */
static char meshgems_passport_str[] = "2c7d18fc33c9f3d84249328557392ad4ac301e0da10e2843713d356d7345e8afe11bab15e39ded25e78b0e81cd99b9178eca15a63d"; 
#define meshgems_passport_str_len (106)
static unsigned char meshgems_digest_key[] = { 0xab, 0xa4, 0xbc, 0x94, 0x4c, 0xa8, 0x11, 0x8b };
#define meshgems_digest_len (8)
#define meshgems_digest_key_len (8)
#define meshgems_digest_str_len (16)
#ifndef __MESHGEMS_CYPHER_H__
#define __MESHGEMS_CYPHER_H__


static inline void meshgems_cypher(unsigned char *data_in, unsigned char *data_out,
    unsigned int dlen, unsigned char *key, unsigned int klen)
{
  unsigned int i, j;


  for(i = 0, j = 0;i < dlen;i++, j++) {
    if(j >= klen){
      j = 0;
    }
    data_out[i] = data_in[i] ^ key[j];
  }
}

#define MESHGEMS_DIGEST_LEN (8)
#define MESHGEMS_DIGEST_STR_LEN (2*MESHGEMS_DIGEST_LEN)

static inline void meshgems_compute_simple_digest(unsigned char *digest, unsigned int *n,
    unsigned int nn)
{
  unsigned int i, j;


  j = 0;
  for(i = 0;i < MESHGEMS_DIGEST_LEN;i++) {
    digest[i] = (unsigned char) (n[j] & 0xFF);
    if(++j >= nn)
      j = 0;
  }
  if(++j >= nn)
    j = 0;
  for(i = 0;i < MESHGEMS_DIGEST_LEN;i++) {
    digest[i] += (unsigned char) ((n[j] >> 8) & 0xFF);
    if(++j >= nn)
      j = 0;
  }
  j++;
  if(++j >= nn)
    j = 0;
  for(i = 0;i < MESHGEMS_DIGEST_LEN;i++) {
    digest[i] += (unsigned char) ((n[j] >> 16) & 0xFF);
    if(++j >= nn)
      j = 0;
  }
  if(++j >= nn)
    j = 0;
  for(i = 0;i < MESHGEMS_DIGEST_LEN;i++) {
    digest[i] += (unsigned char) ((n[j] >> 24) & 0xFF);
    if(++j >= nn)
      j = 0;
  }
}

#endif /* __MESHGEMS_CYPHER_H__ */
#ifdef __MESHGEMS_H__
#ifndef __MESHGEMS_CAD_DIGEST_H__
#define __MESHGEMS_CAD_DIGEST_H__


static inline meshgems_status_t meshgems_cad_compute_digest(meshgems_cad_t *c, unsigned char *digest)
{
  meshgems_integer i, j, nf, ne;
  meshgems_cad_face_t *f;
  meshgems_cad_edge_t *e;
  meshgems_real tmin, tmax;
  unsigned int nn[4];

  nn[0] = nn[1] = nn[2] = nn[3] = 0;

  if(meshgems_cad_get_face_count(c, &nf) == MESHGEMS_STATUS_OK) {
    nn[0] = (int) nf;
    for(i = 1;i <= nf;i++) {
      if(meshgems_cad_get_face(c, i, &f) != MESHGEMS_STATUS_OK)
        continue;
      if(meshgems_cad_face_get_edge_count(f, &ne) != MESHGEMS_STATUS_OK)
        continue;
      nn[1] += (int) ne;
      for(j = 1;j <= ne;j++) {
        if(meshgems_cad_face_get_edge(f, j, &e) != MESHGEMS_STATUS_OK)
          continue;
        if(meshgems_cad_edge_get_range(e, &tmin, &tmax) != MESHGEMS_STATUS_OK)
          continue;
        nn[2] += ((int) tmin) % 215487;
        nn[3] += ((int) tmax) % 434590;
        nn[2] = nn[2] % 240185;
        nn[3] = nn[3] % 365013;
      }
    }

  }
  meshgems_compute_simple_digest(digest, nn, 4);

  return MESHGEMS_STATUS_OK;
}

#endif

#ifndef __MESHGEMS_MESH_DIGEST_H__
#define __MESHGEMS_MESH_DIGEST_H__


static inline meshgems_status_t meshgems_mesh_compute_digest(meshgems_mesh_t *m, unsigned char *digest)
{
  meshgems_integer n;
  unsigned int nn[4];

  nn[0] = nn[1] = nn[2] = nn[3] = 0;

  if (meshgems_mesh_get_vertex_count(m, &n) == MESHGEMS_STATUS_OK)
    nn[0] = (int) n;

  if (meshgems_mesh_get_edge_count(m, &n) == MESHGEMS_STATUS_OK)
    nn[1] = (int) n;

  if (meshgems_mesh_get_triangle_count(m, &n) == MESHGEMS_STATUS_OK)
    nn[2] += (int) n;
  if (meshgems_mesh_get_quadrangle_count(m, &n) == MESHGEMS_STATUS_OK)
    nn[2] += (int) n;

  if (meshgems_mesh_get_tetrahedron_count(m, &n) == MESHGEMS_STATUS_OK)
    nn[3] += (int) n;
  if (meshgems_mesh_get_hexahedron_count(m, &n) == MESHGEMS_STATUS_OK)
    nn[3] += (int) n;

  meshgems_compute_simple_digest(digest, nn, 4);

  return MESHGEMS_STATUS_OK;
}

#endif
#endif 

#define MESHGEMS_KEY_STR_LEN (meshgems_passport_str_len+meshgems_digest_str_len)

static inline void meshgems_print_byte(char *str, unsigned char c)
{
  static const char cvt[16] = {'0','1','2','3','4','5','6','7','8','9','a','b','c','d','e', 'f'};
  if(str){
    str[0] = cvt[c >> 4];
    str[1] = cvt[c % 16];
    str[2] = 0;
  }
}

#ifdef __MESHGEMS_H__

#ifndef MESHGEMS_NO_SHORT_NAMES
#define sign_mesh meshgems_sign_mesh
#endif

static inline meshgems_status_t meshgems_sign_mesh(meshgems_mesh_t *mesh)
{
  unsigned char digest[MESHGEMS_DIGEST_LEN], cdigest[MESHGEMS_DIGEST_LEN];
  int i, j;
  char str[MESHGEMS_KEY_STR_LEN+1];
  meshgems_status_t ret;

  ret = MESHGEMS_STATUS_OK;
  if(!mesh)
    return MESHGEMS_STATUS_ERROR;

  ret = meshgems_mesh_compute_digest(mesh, digest);
  if(ret != MESHGEMS_STATUS_OK)
    return ret;

  meshgems_cypher(digest, cdigest, MESHGEMS_DIGEST_LEN, meshgems_digest_key,
      meshgems_digest_key_len);

  j = 0;
  for(i = 0;i < meshgems_passport_str_len;i++, j++) {
    str[j] = meshgems_passport_str[i];
  }
  for(i = 0;i < meshgems_digest_len;i++, j += 2) {
    meshgems_print_byte(str + j, cdigest[i]);
  }
  str[MESHGEMS_KEY_STR_LEN] = 0;

  ret = meshgems_mesh_set_signature(mesh, str, MESHGEMS_KEY_STR_LEN);
 
  return ret;
}

#ifndef MESHGEMS_NO_SHORT_NAMES
#define sign_cad meshgems_sign_cad
#endif

static inline meshgems_status_t meshgems_sign_cad(meshgems_cad_t *cad)
{
  unsigned char digest[MESHGEMS_DIGEST_LEN], cdigest[MESHGEMS_DIGEST_LEN];
  int i, j;
  char str[MESHGEMS_KEY_STR_LEN+1];
  meshgems_status_t ret;

  ret = MESHGEMS_STATUS_OK;
  if(!cad)
    return MESHGEMS_STATUS_ERROR;

  ret = meshgems_cad_compute_digest(cad, digest);
  if(ret != MESHGEMS_STATUS_OK)
    return ret;

  meshgems_cypher(digest, cdigest, MESHGEMS_DIGEST_LEN, meshgems_digest_key,
      meshgems_digest_key_len);

  j = 0;
  for(i = 0;i < meshgems_passport_str_len;i++, j++) {
    str[j] = meshgems_passport_str[i];
  }
  for(i = 0;i < meshgems_digest_len;i++, j += 2) {
    meshgems_print_byte(str + j, cdigest[i]);
  }
  str[MESHGEMS_KEY_STR_LEN] = 0;

  ret = meshgems_cad_set_signature(cad, str, MESHGEMS_KEY_STR_LEN);

  return ret;
}

#endif /* __MESHGEMS_H__ */

#ifndef MESHGEMS_NO_SHORT_NAMES
#define compute_key_for_mesh meshgems_compute_key_for_mesh
#endif

static inline void meshgems_compute_key_for_mesh(const char *filename, int n_vertex, int n_edge,
    int n_face, int n_vol, char *str)
{
  unsigned char digest[MESHGEMS_DIGEST_LEN], cdigest[MESHGEMS_DIGEST_LEN];
  int i, j;
  unsigned int nn[4];

  nn[0] = n_vertex;
  nn[1] = n_edge;
  nn[2] = n_face;
  nn[3] = n_vol;
  meshgems_compute_simple_digest(digest, nn, 4);

  meshgems_cypher(digest, cdigest, MESHGEMS_DIGEST_LEN, meshgems_digest_key, meshgems_digest_key_len);

  j = 0;
  for(i = 0;i < meshgems_passport_str_len;i++, j++) {
    str[j] = meshgems_passport_str[i];
  }
  for(i = 0;i < meshgems_digest_len;i++, j += 2) {
    meshgems_print_byte(str + j, cdigest[i]);
  }
  str[MESHGEMS_KEY_STR_LEN] = 0;
}

#ifdef MESHGEMS_INLINE_DEFINED
#undef inline
#undef MESHGEMS_INLINE_DEFINED
#endif /* MESHGEMS_INLINE_DEFINED */

#endif /* __MESHGEMS_PRIVKEY_H_ */
