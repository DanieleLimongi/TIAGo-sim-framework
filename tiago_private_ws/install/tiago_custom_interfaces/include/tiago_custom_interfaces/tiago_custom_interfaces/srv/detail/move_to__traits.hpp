// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from tiago_custom_interfaces:srv/MoveTo.idl
// generated code does not contain a copyright notice

#ifndef TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__MOVE_TO__TRAITS_HPP_
#define TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__MOVE_TO__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "tiago_custom_interfaces/srv/detail/move_to__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'goal'
#include "geometry_msgs/msg/detail/pose_stamped__traits.hpp"

namespace tiago_custom_interfaces
{

namespace srv
{

inline void to_flow_style_yaml(
  const MoveTo_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: q_start
  {
    if (msg.q_start.size() == 0) {
      out << "q_start: []";
    } else {
      out << "q_start: [";
      size_t pending_items = msg.q_start.size();
      for (auto item : msg.q_start) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: goal
  {
    out << "goal: ";
    to_flow_style_yaml(msg.goal, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const MoveTo_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: q_start
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.q_start.size() == 0) {
      out << "q_start: []\n";
    } else {
      out << "q_start:\n";
      for (auto item : msg.q_start) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: goal
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "goal:\n";
    to_block_style_yaml(msg.goal, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const MoveTo_Request & msg, bool use_flow_style = false)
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
  const tiago_custom_interfaces::srv::MoveTo_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  tiago_custom_interfaces::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use tiago_custom_interfaces::srv::to_yaml() instead")]]
inline std::string to_yaml(const tiago_custom_interfaces::srv::MoveTo_Request & msg)
{
  return tiago_custom_interfaces::srv::to_yaml(msg);
}

template<>
inline const char * data_type<tiago_custom_interfaces::srv::MoveTo_Request>()
{
  return "tiago_custom_interfaces::srv::MoveTo_Request";
}

template<>
inline const char * name<tiago_custom_interfaces::srv::MoveTo_Request>()
{
  return "tiago_custom_interfaces/srv/MoveTo_Request";
}

template<>
struct has_fixed_size<tiago_custom_interfaces::srv::MoveTo_Request>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<tiago_custom_interfaces::srv::MoveTo_Request>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<tiago_custom_interfaces::srv::MoveTo_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace tiago_custom_interfaces
{

namespace srv
{

inline void to_flow_style_yaml(
  const MoveTo_Response & msg,
  std::ostream & out)
{
  out << "{";
  // member: success
  {
    out << "success: ";
    rosidl_generator_traits::value_to_yaml(msg.success, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const MoveTo_Response & msg,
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
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const MoveTo_Response & msg, bool use_flow_style = false)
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
  const tiago_custom_interfaces::srv::MoveTo_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  tiago_custom_interfaces::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use tiago_custom_interfaces::srv::to_yaml() instead")]]
inline std::string to_yaml(const tiago_custom_interfaces::srv::MoveTo_Response & msg)
{
  return tiago_custom_interfaces::srv::to_yaml(msg);
}

template<>
inline const char * data_type<tiago_custom_interfaces::srv::MoveTo_Response>()
{
  return "tiago_custom_interfaces::srv::MoveTo_Response";
}

template<>
inline const char * name<tiago_custom_interfaces::srv::MoveTo_Response>()
{
  return "tiago_custom_interfaces/srv/MoveTo_Response";
}

template<>
struct has_fixed_size<tiago_custom_interfaces::srv::MoveTo_Response>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<tiago_custom_interfaces::srv::MoveTo_Response>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<tiago_custom_interfaces::srv::MoveTo_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<tiago_custom_interfaces::srv::MoveTo>()
{
  return "tiago_custom_interfaces::srv::MoveTo";
}

template<>
inline const char * name<tiago_custom_interfaces::srv::MoveTo>()
{
  return "tiago_custom_interfaces/srv/MoveTo";
}

template<>
struct has_fixed_size<tiago_custom_interfaces::srv::MoveTo>
  : std::integral_constant<
    bool,
    has_fixed_size<tiago_custom_interfaces::srv::MoveTo_Request>::value &&
    has_fixed_size<tiago_custom_interfaces::srv::MoveTo_Response>::value
  >
{
};

template<>
struct has_bounded_size<tiago_custom_interfaces::srv::MoveTo>
  : std::integral_constant<
    bool,
    has_bounded_size<tiago_custom_interfaces::srv::MoveTo_Request>::value &&
    has_bounded_size<tiago_custom_interfaces::srv::MoveTo_Response>::value
  >
{
};

template<>
struct is_service<tiago_custom_interfaces::srv::MoveTo>
  : std::true_type
{
};

template<>
struct is_service_request<tiago_custom_interfaces::srv::MoveTo_Request>
  : std::true_type
{
};

template<>
struct is_service_response<tiago_custom_interfaces::srv::MoveTo_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__MOVE_TO__TRAITS_HPP_
