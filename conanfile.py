from conan import ConanFile
from conan.tools.cmake import CMake, cmake_layout, CMakeDeps, CMakeToolchain
from conan.tools.files import collect_libs 

class Pbkdf2Recipe(ConanFile):
    name = "pbkdf2"
    version = "0.1.0"
    settings = "os", "compiler", "build_type", "arch"

    options = {
        "shared": [True, False],
        "fPIC": [True, False]
    }
    default_options = {
        "shared": False,  
        "fPIC": True
    }

    exports_sources = (
        "CMakeLists.txt",
        "include/*",
        "src/*",
        "test_package/*",
    )
    def requirements(self):
        self.requires("openssl/[>=3 <4]")
        self.requires("cli11/[>=2 <3]")
        self.requires("nlohmann_json/[>=3 <4]")

    def config_options(self):
        if self.settings.os == "Windows":
            self.options.rm_safe("fPIC")

    def configure(self):
        if self.options.shared:
            self.options.rm_safe("fPIC")
        if self.options.shared:
            self.options.shared = True

    def layout(self):
        cmake_layout(self)

    def generate(self):
        deps = CMakeDeps(self)
        deps.generate()

        tc =CMakeToolchain(self)
        tc.cache_variables["PBKDF2_PROJECT_VERSION"] = self.version
        tc.generate()

    def build(self):
        from conan.tools.cmake import CMake
        cmake = CMake(self)
        cmake.configure()
        cmake.build()

    def package(self):
        from conan.tools.cmake import CMake
        cmake = CMake(self)
        cmake.install()

    def package_info(self):
        self.cpp_info.libs = collect_libs(self)
        if not self.options.shared:
            self.cpp_info.defines.append("PBKDF2_STATIC") 