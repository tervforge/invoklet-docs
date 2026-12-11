---
title: Theme keys
description: Every color, metric and icon key an Invoklet theme can set.
---

# Interface theme keys

Every key a [theme](themes.md) can set, grouped by section. The type decides which section of a
theme file the key goes in: see [Theme file format](themes.md#theme-file-format).

## Palette and focus ring

| Key | Type | Purpose | Alias of |
| --- | --- | --- | --- |
| `ButtonBackground` | `color` | Fluent button background |  |
| `ButtonBackgroundDisabled` | `color` | Fluent button background when disabled |  |
| `ButtonBackgroundPointerOver` | `color` | Fluent button background when hovered |  |
| `ButtonBackgroundPressed` | `color` | Fluent button background when pressed |  |
| `ButtonBorderBrush` | `color` | Fluent button border |  |
| `ButtonBorderBrushDisabled` | `color` | Fluent button border when disabled |  |
| `ButtonBorderBrushPointerOver` | `color` | Fluent button border when hovered |  |
| `ButtonBorderBrushPressed` | `color` | Fluent button border when pressed |  |
| `ButtonForeground` | `color` | Fluent button foreground |  |
| `ButtonForegroundDisabled` | `color` | Fluent button foreground when disabled |  |
| `ButtonForegroundPointerOver` | `color` | Fluent button foreground when hovered |  |
| `ButtonForegroundPressed` | `color` | Fluent button foreground when pressed |  |
| `ComboBoxDropDownBackground` | `color` | Fluent combo box dropdown background |  |
| `ComboBoxDropDownBorderBrush` | `color` | Fluent combo box dropdown border |  |
| `ExpanderChevronForeground` | `color` | Fluent expander chevron foreground |  |
| `ExpanderChevronForegroundDisabled` | `color` | Fluent expander chevron foreground when disabled |  |
| `ExpanderChevronForegroundPointerOver` | `color` | Fluent expander chevron foreground when hovered |  |
| `ExpanderChevronForegroundPressed` | `color` | Fluent expander chevron foreground when pressed |  |
| `ExpanderContentBackground` | `color` | Fluent expander content background |  |
| `ExpanderContentBorderBrush` | `color` | Fluent expander content border |  |
| `ExpanderHeaderBackground` | `color` | Fluent expander header background |  |
| `ExpanderHeaderBackgroundDisabled` | `color` | Fluent expander header background when disabled |  |
| `ExpanderHeaderBackgroundPointerOver` | `color` | Fluent expander header background when hovered |  |
| `ExpanderHeaderBackgroundPressed` | `color` | Fluent expander header background when pressed |  |
| `ExpanderHeaderBorderBrush` | `color` | Fluent expander header border |  |
| `ExpanderHeaderBorderBrushDisabled` | `color` | Fluent expander header border when disabled |  |
| `ExpanderHeaderBorderBrushPointerOver` | `color` | Fluent expander header border when hovered |  |
| `ExpanderHeaderBorderBrushPressed` | `color` | Fluent expander header border when pressed |  |
| `ExpanderHeaderForeground` | `color` | Fluent expander header foreground |  |
| `ExpanderHeaderForegroundDisabled` | `color` | Fluent expander header foreground when disabled |  |
| `ExpanderHeaderForegroundPointerOver` | `color` | Fluent expander header foreground when hovered |  |
| `ExpanderHeaderForegroundPressed` | `color` | Fluent expander header foreground when pressed |  |
| `Invoklet.Accent.BackgroundBrush` | `color` | Accent background for selected items |  |
| `Invoklet.Accent.ForegroundBrush` | `color` | Text and icons on the accent background |  |
| `Invoklet.Border.BackgroundBrush` | `color` | Borders around interface surfaces |  |
| `Invoklet.Button.Primary.BackgroundBrush` | `color` | Background of primary buttons |  |
| `Invoklet.Button.Primary.ForegroundBrush` | `color` | Text and icons on primary buttons |  |
| `Invoklet.Button.Primary.HoverBrush` | `color` | Background of hovered primary buttons |  |
| `Invoklet.Button.Primary.PressedBrush` | `color` | Background of pressed primary buttons |  |
| `Invoklet.Button.Secondary.BorderBrush` | `color` | Border of secondary buttons |  |
| `Invoklet.Diagnostic.ErrorBrush` | `color` | Compiler and analyzer error markers |  |
| `Invoklet.Diagnostic.InfoBrush` | `color` | Compiler and analyzer information markers |  |
| `Invoklet.Diagnostic.WarningBrush` | `color` | Compiler and analyzer warning markers |  |
| `Invoklet.Dump.BoolBrush` | `color` | Boolean values in dump output |  |
| `Invoklet.Dump.ColumnHeaderBrush` | `color` | Background of dump column headers |  |
| `Invoklet.Dump.ColumnHeaderForegroundBrush` | `color` | Text of dump column headers |  |
| `Invoklet.Dump.DateTimeBrush` | `color` | Date and time values in dump output |  |
| `Invoklet.Dump.EnumBrush` | `color` | Enumeration values in dump output |  |
| `Invoklet.Dump.HighlightBrush` | `color` | Background of highlighted dump content |  |
| `Invoklet.Dump.HighlightForegroundBrush` | `color` | Text of highlighted dump content |  |
| `Invoklet.Dump.NumberBrush` | `color` | Numeric values in dump output |  |
| `Invoklet.Dump.PropertyNameBrush` | `color` | Property names in dump output |  |
| `Invoklet.Dump.StringBrush` | `color` | String literals in dump output |  |
| `Invoklet.Dump.TableBorderBrush` | `color` | Borders and dividers in dump tables |  |
| `Invoklet.Dump.TableEvenRowBrush` | `color` | Background of even rows in dump tables |  |
| `Invoklet.Dump.TableHeaderBrush` | `color` | Background of dump table headers |  |
| `Invoklet.Dump.TableHeaderForegroundBrush` | `color` | Text of dump table headers |  |
| `Invoklet.Editor.ActiveScopeGuideBrush` | `color` | Guide for the active code scope |  |
| `Invoklet.Editor.BackgroundBrush` | `color` | Background of the code editor |  |
| `Invoklet.Editor.BraceMatchBrush` | `color` | Highlight for a matching brace pair |  |
| `Invoklet.Editor.BraceMismatchBrush` | `color` | Highlight for an unmatched brace |  |
| `Invoklet.Editor.SelectionBrush` | `color` | Background of selected code |  |
| `Invoklet.Focus.BorderBrush` | `color` | Outer edge of the keyboard focus ring |  |
| `Invoklet.Focus.ContrastBrush` | `color` | Inner contrast edge of the keyboard focus ring |  |
| `Invoklet.Focus.ContrastThickness` | `thickness` | Thickness of the inner focus edge |  |
| `Invoklet.Focus.CornerRadius` | `cornerRadius` | Outer radius of the focus ring |  |
| `Invoklet.Focus.InnerCornerRadius` | `cornerRadius` | Inner radius of the focus ring |  |
| `Invoklet.Focus.Thickness` | `thickness` | Thickness of the outer focus edge |  |
| `Invoklet.Folding.ChevronBrush` | `color` | Editor fold toggle color |  |
| `Invoklet.Folding.ChevronHoverBrush` | `color` | Hovered editor fold toggle color |  |
| `Invoklet.Folding.LineBrush` | `color` | Editor folding guide color |  |
| `Invoklet.Icon.DebugBrush` | `color` | Color of the Debug icon |  |
| `Invoklet.Icon.DisabledBrush` | `color` | Color of disabled toolbar icons |  |
| `Invoklet.Icon.PlayBrush` | `color` | Color of the Run icon |  |
| `Invoklet.Icon.StepBrush` | `color` | Color of debugger stepping icons |  |
| `Invoklet.Icon.StopBrush` | `color` | Color of the Stop icon |  |
| `Invoklet.Margin.BreakpointBrush` | `color` | Default breakpoint marker color |  |
| `Invoklet.Margin.BreakpointConditionBadgeBrush` | `color` | Conditional breakpoint badge color |  |
| `Invoklet.Margin.BreakpointPreviewBrush` | `color` | Breakpoint preview marker color |  |
| `Invoklet.Margin.BreakpointUnverifiedBrush` | `color` | Unverified breakpoint marker color |  |
| `Invoklet.Margin.BreakpointVerifiedBrush` | `color` | Verified breakpoint marker color |  |
| `Invoklet.Margin.CurrentLineBrush` | `color` | Current line marker in the editor margin |  |
| `Invoklet.Margin.DebugArrowBrush` | `color` | Debugger execution arrow color |  |
| `Invoklet.Margin.DebugLineBrush` | `color` | Background of the debugger execution line |  |
| `Invoklet.Margin.LineNumberBrush` | `color` | Editor line number color |  |
| `Invoklet.Output.BackgroundBrush` | `color` | Background of the results panel |  |
| `Invoklet.Output.ErrorForeground` | `color` | Text of execution errors |  |
| `Invoklet.Output.StackTraceForeground` | `color` | Text of execution stack traces |  |
| `Invoklet.Panel.BackgroundBrush` | `color` | Background of tool panels |  |
| `Invoklet.Separator.BackgroundBrush` | `color` | Dividers between interface elements |  |
| `Invoklet.Sidebar.BackgroundBrush` | `color` | Background of the navigation sidebar |  |
| `Invoklet.Status.CancelledBrush` | `color` | Cancelled status indicator |  |
| `Invoklet.Status.ErrorBrush` | `color` | Failed status indicator |  |
| `Invoklet.Status.PausedBrush` | `color` | Paused status indicator |  |
| `Invoklet.Status.RunningBrush` | `color` | Running status indicator |  |
| `Invoklet.Status.SuccessBrush` | `color` | Successful status indicator |  |
| `Invoklet.StatusBar.BackgroundBrush` | `color` | Background of the status bar |  |
| `Invoklet.StatusBar.ForegroundBrush` | `color` | Text and icons in the status bar |  |
| `Invoklet.Tab.AccentBrush` | `color` | Accent brush for document tabs |  |
| `Invoklet.Tab.AccentColor` | `color` | Accent color for document tabs |  |
| `Invoklet.Tab.DirtyBrush` | `color` | Unsaved changes indicator on document tabs |  |
| `Invoklet.Text.PrimaryBrush` | `color` | Primary interface text |  |
| `Invoklet.Text.SecondaryBrush` | `color` | Secondary interface text |  |
| `Invoklet.TitleBar.BackgroundBrush` | `color` | Background of the window title bar |  |
| `Invoklet.ToolTab.SelectedBackgroundBrush` | `color` | Background of the selected tool tab |  |
| `Invoklet.ToolTab.SelectedBorderBrush` | `color` | Border of the selected tool tab |  |
| `Invoklet.ToolTab.SelectedForegroundBrush` | `color` | Text of the selected tool tab |  |
| `Invoklet.Toolbar.BackgroundBrush` | `color` | Background of the main toolbar |  |
| `Invoklet.Toolbar.BorderBrush` | `color` | Border beneath the main toolbar |  |
| `Invoklet.Toolbar.Button.HoverBrush` | `color` | Background of hovered toolbar buttons |  |
| `MenuFlyoutItemForeground` | `color` | Fluent menu item foreground |  |
| `MenuFlyoutItemForegroundDisabled` | `color` | Fluent menu item foreground when disabled |  |
| `MenuFlyoutItemForegroundPointerOver` | `color` | Fluent menu item foreground when hovered |  |
| `MenuFlyoutItemForegroundPressed` | `color` | Fluent menu item foreground when pressed |  |
| `MenuFlyoutItemKeyboardAcceleratorTextForeground` | `color` | Fluent menu item shortcut text foreground |  |
| `MenuFlyoutItemKeyboardAcceleratorTextForegroundDisabled` | `color` | Fluent menu item shortcut text foreground when disabled |  |
| `MenuFlyoutItemKeyboardAcceleratorTextForegroundPointerOver` | `color` | Fluent menu item shortcut text foreground when hovered |  |
| `MenuFlyoutItemKeyboardAcceleratorTextForegroundPressed` | `color` | Fluent menu item shortcut text foreground when pressed |  |
| `MenuFlyoutPresenterBackground` | `color` | Fluent menu and submenu background |  |
| `MenuFlyoutPresenterBorderBrush` | `color` | Fluent menu and submenu border |  |

## Metrics

| Key | Type | Purpose | Alias of |
| --- | --- | --- | --- |
| `ComboBoxDropdownBorderPadding` | `thickness` | Padding inside Fluent combo box dropdowns |  |
| `ControlCornerRadius` | `cornerRadius` | Fluent control corner radius | `Invoklet.Radius.Control` |
| `Invoklet.Dialog.ActionsMargin` | `thickness` | Margin before the dialog action row |  |
| `Invoklet.Dialog.Padding` | `thickness` | Padding inside dialogs |  |
| `Invoklet.Padding.IconButton` | `thickness` | Padding inside compact icon buttons |  |
| `Invoklet.Radius.Control` | `cornerRadius` | Corner radius of interface controls |  |
| `Invoklet.Radius.Overlay` | `cornerRadius` | Corner radius of windows, dialogs and popups |  |
| `Invoklet.Radius.OverlayInner` | `cornerRadius` | Radius inside a one-pixel window border |  |
| `Invoklet.Radius.OverlayInnerTop` | `cornerRadius` | Radius of the top corners inside a one-pixel window border |  |
| `Invoklet.Radius.Selection` | `cornerRadius` | Corner radius of selection highlights |  |
| `Invoklet.Size.Control` | `double` | Common height of form buttons and fields |  |
| `Invoklet.Size.DialogButton` | `double` | Minimum width of dialog action buttons |  |
| `Invoklet.Size.IconButton` | `double` | Size of compact icon buttons |  |
| `Invoklet.Size.NestedTab` | `double` | Height of a tab inside a tool panel |  |
| `Invoklet.Size.PanelTab` | `double` | Height of a tool panel tab |  |
| `Invoklet.Size.ToolbarIcon` | `double` | Size of toolbar icons |  |
| `Invoklet.Space.Control` | `double` | Spacing between controls in a group |  |
| `Invoklet.Space.Section` | `double` | Spacing between interface sections |  |
| `Invoklet.Space.Tight` | `double` | Spacing between closely related items |  |
| `Invoklet.Type.Body` | `double` | Default interface text size |  |
| `Invoklet.Type.Caption` | `double` | Caption and secondary label text size |  |
| `Invoklet.Type.DialogTitle` | `double` | Dialog title text size |  |
| `MenuFlyoutPresenterThemePadding` | `thickness` | Padding inside Fluent menus |  |
| `OverlayCornerRadius` | `cornerRadius` | Fluent popup corner radius | `Invoklet.Radius.Overlay` |

## Icons

| Key | Type | Purpose | Alias of |
| --- | --- | --- | --- |
| `AsmIcon.Assembly` | `geometry` | Assembly in Assembly Explorer |  |
| `AsmIcon.BaseTypes` | `geometry` | Base types in Assembly Explorer |  |
| `AsmIcon.Delegate` | `geometry` | Delegate in Assembly Explorer |  |
| `AsmIcon.DerivedTypes` | `geometry` | Derived types in Assembly Explorer |  |
| `AsmIcon.Enum` | `geometry` | Enumeration in Assembly Explorer |  |
| `AsmIcon.Event` | `geometry` | Event in Assembly Explorer |  |
| `AsmIcon.Field` | `geometry` | Field in Assembly Explorer |  |
| `AsmIcon.Interface` | `geometry` | Interface in Assembly Explorer |  |
| `AsmIcon.Member` | `geometry` | Member in Assembly Explorer |  |
| `AsmIcon.Namespace` | `geometry` | Namespace in Assembly Explorer |  |
| `AsmIcon.Property` | `geometry` | Property in Assembly Explorer |  |
| `AsmIcon.References` | `geometry` | References in Assembly Explorer |  |
| `AsmIcon.Resource` | `geometry` | Embedded resource in Assembly Explorer |  |
| `AsmIcon.Type` | `geometry` | Type in Assembly Explorer |  |
| `AsmOverlay.Internal` | `geometry` | Internal member badge in Assembly Explorer |  |
| `AsmOverlay.Private` | `geometry` | Private member badge in Assembly Explorer |  |
| `AsmOverlay.Protected` | `geometry` | Protected member badge in Assembly Explorer |  |
| `AsmOverlay.Static` | `geometry` | Static member badge in Assembly Explorer |  |
| `Icon.Breakpoint` | `geometry` | Breakpoint in the editor gutter |  |
| `Icon.BreakpointCondition` | `geometry` | Condition badge on a breakpoint |  |
| `Icon.Broom` | `geometry` | Refactor code in the editor |  |
| `Icon.Bug` | `geometry` | Start debugging |  |
| `Icon.CheckCircle` | `geometry` | Successful status indicator |  |
| `Icon.ChevronDown` | `geometry` | Expand a list or open a dropdown |  |
| `Icon.ChevronLeft` | `geometry` | Navigate back or collapse left |  |
| `Icon.ChevronRight` | `geometry` | Navigate forward or expand right |  |
| `Icon.Close` | `geometry` | Close a tab or window |  |
| `Icon.ConnectionAdd` | `geometry` | Add a connection |  |
| `Icon.ConnectionAttached` | `geometry` | Connection attached to a script |  |
| `Icon.ConnectionGroup` | `geometry` | Folder grouping connections |  |
| `Icon.DebugArrow` | `geometry` | Current debugger execution position |  |
| `Icon.DebugStepInto` | `geometry` | Step into the current call |  |
| `Icon.DebugStepOut` | `geometry` | Step out of the current method |  |
| `Icon.DebugStepOver` | `geometry` | Step over the current statement |  |
| `Icon.Delete` | `geometry` | Delete an item |  |
| `Icon.DriverDatabase` | `geometry` | Database connection driver |  |
| `Icon.DriverGrpc` | `geometry` | gRPC connection driver |  |
| `Icon.DriverHttp` | `geometry` | HTTP connection driver |  |
| `Icon.Duplicate` | `geometry` | Duplicate an item |  |
| `Icon.FolderOpen` | `geometry` | Open a folder |  |
| `Icon.Hammer` | `geometry` | Generate code in the editor |  |
| `Icon.LanguageCSharp` | `geometry` | C# script language |  |
| `Icon.LanguageVb` | `geometry` | Visual Basic script language |  |
| `Icon.Lightbulb` | `geometry` | Editor quick actions |  |
| `Icon.Minus` | `geometry` | Remove or collapse an item |  |
| `Icon.NavigationConnections` | `geometry` | Connections navigation panel |  |
| `Icon.NavigationSamples` | `geometry` | Samples navigation panel |  |
| `Icon.NavigationScripts` | `geometry` | Scripts navigation panel |  |
| `Icon.PanelBottom` | `geometry` | Toggle the bottom panel |  |
| `Icon.Pause` | `geometry` | Pause script execution |  |
| `Icon.Play` | `geometry` | Run the current script |  |
| `Icon.Plus` | `geometry` | Add an item |  |
| `Icon.PreviewSide` | `geometry` | Show the preview beside the editor |  |
| `Icon.Rename` | `geometry` | Rename an item |  |
| `Icon.RunToCursor` | `geometry` | Run the debugger to the cursor |  |
| `Icon.Save` | `geometry` | Save a script |  |
| `Icon.Settings` | `geometry` | Open Preferences |  |
| `Icon.SidebarLeft` | `geometry` | Toggle the sidebar |  |
| `Icon.Stop` | `geometry` | Stop script execution |  |
| `Icon.Sync` | `geometry` | Refresh or synchronize |  |
| `Icon.Warning` | `geometry` | Warning indicator |  |
| `Icon.Wrench` | `geometry` | Apply a code fix in the editor |  |
