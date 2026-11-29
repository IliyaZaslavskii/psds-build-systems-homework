cmake_minimum_required(VERSION 3.28)

project(pbkdf2 VERSION 0.1.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(nlohmann_json CONFIG REQUIRED)
find_package(CLI11 CONFIG REQUIRED)
find_package(OpenSSL CONFIG REQUIRED)

add_library(pbkdf2
    src/pbkdf2.cxx
)

target_include_directories(pbkdf2 PUBLIC include)
target_link_libraries(pbkdf2 PRIVATE OpenSSL::Crypto)
target_compile_definitions(pbkdf2 PUBLIC PBKDF2_VERSION="${PROJECT_VERSION}")

if(NOT BUILD_SHARED_LIBS)
    target_compile_definitions(pbkdf2 PUBLIC PBKDF2_STATIC)
endif()

add_executable(derive_key
    src/main.cxx
    src/app_arguments.cxx
    src/hex.cxx
)

target_link_libraries(derive_key PRIVATE
    pbkdf2
    nlohmann_json::nlohmann_json
    CLI11::CLI11
)

include(GNUInstallDirs)

install(TARGETS pbkdf2
    LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
    ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}
    RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
    PUBLIC_HEADER DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}
)

install(FILES
    include/pbkdf2.hpp
    DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}
)
install(FILES
    include/pbkdf2/compatibility.hpp
    DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}/pbkdf2
)

install(TARGETS derive_key
    RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
) 