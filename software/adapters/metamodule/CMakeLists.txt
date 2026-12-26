cmake_minimum_required(VERSION 3.22)
include("${METAMODULE_SDK_DIR}/plugin.cmake")
project(tzdm VERSION 2.0.0 LANGUAGES C CXX ASM)
set(rack "${CMAKE_CURRENT_SOURCE_DIR}/../rack")
configure_file("${rack}/plugin.json" plugin.json COPYONLY)
add_library(fold STATIC "${rack}/plugin.cpp")
target_compile_options(fold PRIVATE -fno-fast-math -ffp-contract=off)
add_custom_target(tzdm_graphics ALL
  COMMAND node "${CMAKE_CURRENT_SOURCE_DIR}/art.mjs" "${CMAKE_CURRENT_BINARY_DIR}/assets"
  VERBATIM)
add_dependencies(fold tzdm_graphics)
create_plugin(SOURCE_LIB fold PLUGIN_NAME tzdm
  PLUGIN_JSON "${CMAKE_CURRENT_BINARY_DIR}/plugin.json"
  SOURCE_ASSETS "${CMAKE_CURRENT_BINARY_DIR}/assets"
  DESTINATION "${CMAKE_CURRENT_BINARY_DIR}/out")
