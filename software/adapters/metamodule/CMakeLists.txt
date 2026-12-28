cmake_minimum_required(VERSION 3.22)
# The headless simulator supplies its own plugin.cmake to prelink native code.
if(NOT METAMODULE_HEADLESS)
  execute_process(COMMAND git -C "${METAMODULE_SDK_DIR}" rev-parse HEAD
    OUTPUT_VARIABLE revision OUTPUT_STRIP_TRAILING_WHITESPACE COMMAND_ERROR_IS_FATAL ANY)
  if(NOT revision STREQUAL "b40c239b7968a1684d06b90e2675ce509dfa7cb5")
    message(FATAL_ERROR "Use the firmware-v2.4.3 SDK checkout (api-v2.4.1)")
  endif()
  execute_process(COMMAND git -C "${METAMODULE_SDK_DIR}/cpputil" rev-parse HEAD
    OUTPUT_VARIABLE cpputil_revision OUTPUT_STRIP_TRAILING_WHITESPACE COMMAND_ERROR_IS_FATAL ANY)
  if(NOT cpputil_revision STREQUAL "8ca2f6d07b826d7ce3bc7dcf66aca9d847b85ad1")
    message(FATAL_ERROR "Initialize the SDK's pinned cpputil submodule")
  endif()
  file(SHA256 "${METAMODULE_SDK_DIR}/plugin-libc/lib/libmetamodule-plugin-libc-gcc12.a" libc)
  if(NOT libc STREQUAL "c8059fad4087a137d10cdc58c4a11e3e467000d21338d12411a6c42ea63b816e")
    message(FATAL_ERROR "Unexpected plugin-libc archive")
  endif()
endif()
include("${METAMODULE_SDK_DIR}/plugin.cmake")
project(tzdm VERSION 2.0.0 LANGUAGES C CXX ASM)
if(NOT METAMODULE_HEADLESS AND NOT CMAKE_CXX_COMPILER_VERSION VERSION_EQUAL "12.3.1")
  message(FATAL_ERROR "Use Arm GNU 12.3.Rel1")
endif()

set(rack "${CMAKE_CURRENT_SOURCE_DIR}/../rack")
configure_file("${rack}/plugin.json" plugin.json COPYONLY)
add_library(fold STATIC "${rack}/plugin.cpp")
target_compile_options(fold PRIVATE -fno-fast-math -ffp-contract=off)
# The Linux simulator prelinks this archive and localizes its C++ symbols.
if(METAMODULE_HEADLESS AND CMAKE_CXX_COMPILER_ID STREQUAL "GNU")
  target_compile_options(fold PRIVATE -fno-gnu-unique)
endif()
add_custom_target(tzdm_graphics ALL
  COMMAND node "${CMAKE_CURRENT_SOURCE_DIR}/art.mjs" "${CMAKE_CURRENT_BINARY_DIR}/assets"
  VERBATIM)
add_dependencies(fold tzdm_graphics)
create_plugin(SOURCE_LIB fold PLUGIN_NAME tzdm
  PLUGIN_JSON "${CMAKE_CURRENT_BINARY_DIR}/plugin.json"
  SOURCE_ASSETS "${CMAKE_CURRENT_BINARY_DIR}/assets"
  DESTINATION "${CMAKE_CURRENT_BINARY_DIR}/out")

# Opt-in Linux headless probe. Only the test command intercepts main.
if(METAMODULE_HEADLESS AND TZDM_RESET_TEST)
  target_sources(simulator PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/reset.cpp")
  target_link_options(simulator PRIVATE -Wl,--wrap=main)
endif()
