// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from tiago_custom_interfaces:srv/ExecutePickPlaceTask.idl
// generated code does not contain a copyright notice

#ifndef TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__EXECUTE_PICK_PLACE_TASK__TRAITS_HPP_
#define TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__EXECUTE_PICK_PLACE_TASK__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "tiago_custom_interfaces/srv/detail/execute_pick_place_task__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'pick_pose'
// Member 'place_pose'
#include "geometry_msgs/msg/detail/pose_stamped__traits.hpp"

namespace tiago_custom_interfaces
{

namespace srv
{

inline void to_flow_style_yaml(
  const ExecutePickPlaceTask_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: object_name
  {
    out << "object_name: ";
    rosidl_generator_traits::value_to_yaml(msg.object_name, out);
    out << ", ";
  }

  // member: pick_pose
  {
    out << "pick_pose: ";
    to_flow_style_yaml(msg.pick_pose, out);
    out << ", ";
  }

  // member: place_pose
  {
    out << "place_pose: ";
    to_flow_style_yaml(msg.place_pose, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ExecutePickPlaceTask_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: object_name
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "object_name: ";
    rosidl_generator_traits::value_to_yaml(msg.object_name, out);
    out << "\n";
  }

  // member: pick_pose
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "pick_pose:\n";
    to_block_style_yaml(msg.pick_pose, out, indentation + 2);
  }

  // member: place_pose
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "place_pose:\n";
    to_block_style_yaml(msg.place_pose, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ExecutePickPlaceTask_Request & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace srv

}  // namespace tiago_custom_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use tiago_custom_interfaces::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  tiago_custom_interfaces::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use tiago_custom_interfaces::srv::to_yaml() instead")]]
inline std::string to_yaml(const tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request & msg)
{
  return tiago_custom_interfaces::srv::to_yaml(msg);
}

template<>
inline const char * data_type<tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request>()
{
  return "tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request";
}

template<>
inline const char * name<tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request>()
{
  return "tiago_custom_interfaces/srv/ExecutePickPlaceTask_Request";
}

template<>
struct has_fixed_size<tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace tiago_custom_interfaces
{

namespace srv
{

inline void to_flow_style_yaml(
  const ExecutePickPlaceTask_Response & msg,
  std::ostream & out)
{
  out << "{";
  // member: success
  {
    out << "success: ";
    rosidl_generator_traits::value_to_yaml(msg.success, out);
    out << ", ";
  }

  // member: message
  {
    out << "message: ";
    rosidl_generator_traits::value_to_yaml(msg.message, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ExecutePickPlaceTask_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: success
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "success: ";
    rosidl_generator_traits::value_to_yaml(msg.success, out);
    out << "\n";
  }

  // member: message
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "message: ";
    rosidl_generator_traits::value_to_yaml(msg.message, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ExecutePickPlaceTask_Response & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace srv

}  // namespace tiago_custom_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use tiago_custom_interfaces::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  tiago_custom_interfaces::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use tiago_custom_interfaces::srv::to_yaml() instead")]]
inline std::string to_yaml(const tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response & msg)
{
  return tiago_custom_interfaces::srv::to_yaml(msg);
}

template<>
inline const char * data_type<tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response>()
{
  return "tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response";
}

template<>
inline const char * name<tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response>()
{
  return "tiago_custom_interfaces/srv/ExecutePickPlaceTask_Response";
}

template<>
struct has_fixed_size<tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<tiago_custom_interfaces::srv::ExecutePickPlaceTask>()
{
  return "tiago_custom_interfaces::srv::ExecutePickPlaceTask";
}

template<>
inline const char * name<tiago_custom_interfaces::srv::ExecutePickPlaceTask>()
{
  return "tiago_custom_interfaces/srv/ExecutePickPlaceTask";
}

template<>
struct has_fixed_size<tiago_custom_interfaces::srv::ExecutePickPlaceTask>
  : std::integral_constant<
    bool,
    has_fixed_size<tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request>::value &&
    has_fixed_size<tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response>::value
  >
{
};

template<>
struct has_bounded_size<tiago_custom_interfaces::srv::ExecutePickPlaceTask>
  : std::integral_constant<
    bool,
    has_bounded_size<tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request>::value &&
    has_bounded_size<tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response>::value
  >
{
};

template<>
struct is_service<tiago_custom_interfaces::srv::ExecutePickPlaceTask>
  : std::true_type
{
};

template<>
struct is_service_request<tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request>
  : std::true_type
{
};

template<>
struct is_service_response<tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__EXECUTE_PICK_PLACE_TASK__TRAITS_HPP_
