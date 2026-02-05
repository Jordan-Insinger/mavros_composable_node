cmake_minimum_required(VERSION 3.8)
project(mavros_composable_node)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  set(ament_cmake_copyright_FOUND TRUE)
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp_components REQUIRED)
find_package(rclcpp REQUIRED)
find_package(mavros_msgs REQUIRED)
find_package(std_msgs REQUIRED)

include_directories(include)

add_library(mavros_composable_node SHARED
  src/mavros_composable_node.cpp
)

ament_target_dependencies(
  mavros_composable_node
  "rclcpp"
  "rclcpp_components"
  "mavros_msgs"
  "std_msgs"
)

rclcpp_components_register_node(mavros_composable_node 
  PLUGIN "mavros_composable_node::MavrosComposableNode"
  EXECUTABLE mavros_composable_node_exe
)

install(DIRECTORY
  launch
  DESTINATION share/${PROJECT_NAME}/
  )

install(TARGETS mavros_composable_node
  DESTINATION lib/${PROJECT_NAME}
)

install(TARGETS mavros_composable_node
  ARCHIVE DESTINATION lib
  LIBRARY DESTINATION lib
  RUNTIME DESTINATION bin
  )

ament_package()
