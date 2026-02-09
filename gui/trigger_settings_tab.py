import customtkinter as ctk
from gui.theme import (
    FONT_TITLE, FONT_SUBTITLE, FONT_SECTION_TITLE, FONT_SECTION_DESCRIPTION,
    FONT_ITEM_LABEL, FONT_ITEM_DESCRIPTION,
    COLOR_TEXT_PRIMARY, COLOR_TEXT_SECONDARY,
    SECTION_STYLE, SETTING_ITEM_STYLE, CHECKBOX_STYLE, ENTRY_STYLE, COMBOBOX_STYLE
)

WEAPON_TYPES = ["手枪", "步枪", "狙击枪", "冲锋枪", "重型武器"]

def populate_trigger_settings(main_window, frame):
    """填充 Trigger 设置页面"""
    main_window.trigger_settings_frame = frame
    
    settings = ctk.CTkScrollableFrame(frame, fg_color="transparent")
    settings.pack(fill="both", expand=True, padx=40, pady=40)
    
    # 加快滚动速度
    settings._parent_canvas.configure(yscrollincrement=5)
    
    create_title_section(settings)
    create_trigger_config_section(main_window, settings)
    create_timing_settings_section(main_window, settings)

def create_title_section(parent):
    """创建页面标题和副标题"""
    title_frame = ctk.CTkFrame(parent, fg_color="transparent")
    title_frame.pack(fill="x", pady=(0, 40))
    
    ctk.CTkLabel(
        title_frame,
        text="🔫  Trigger 设置",
        font=FONT_TITLE,
        text_color=COLOR_TEXT_PRIMARY,
        anchor="w"
    ).pack(side="left")
    
    ctk.CTkLabel(
        title_frame,
        text="配置触发器偏好设置",
        font=FONT_SUBTITLE,
        text_color=COLOR_TEXT_SECONDARY,
        anchor="w"
    ).pack(side="left", padx=(20, 0), pady=(10, 0))

def create_trigger_config_section(main_window, parent):
    """创建 Trigger 配置区"""
    section = create_section_frame(parent)
    create_section_header(section, "🎯  基本配置", "控制触发器行为")
    
    settings_list = [
        ("触发按键", "entry", "TriggerKey", "触发触发器的按键（如 'x' 或 '鼠标4'）"),
        ("切换模式", "checkbox", "ToggleMode", "启用切换模式而非按住模式"),
        ("攻击队友", "checkbox", "AttackOnTeammates", "是否允许触发器攻击队友")
    ]
    
    for i, (label, widget_type, key, desc) in enumerate(settings_list):
        create_setting_item(section, main_window, label, desc, widget_type, key, is_last=(i == len(settings_list) - 1))

def create_timing_settings_section(main_window, parent):
    """创建射击延迟配置区（按武器类型区分）"""
    section = create_section_frame(parent)
    header_frame = create_section_header(section, "⏱️  射击延迟", "微调各类武器射击延迟")

    main_window.active_weapon_type = ctk.StringVar(
        value=main_window.triggerbot.config['Trigger'].get('active_weapon_type', '步枪')
    )

    weapon_dropdown = ctk.CTkOptionMenu(
        header_frame,
        variable=main_window.active_weapon_type,
        values=WEAPON_TYPES,
        command=lambda e: main_window.update_weapon_settings_display(),
        **COMBOBOX_STYLE
    )
    weapon_dropdown.pack(side="right", padx=(0, 10))

    settings_list = [
        ("最小射击延迟", "entry", "ShotDelayMin", "最小射击延迟（秒）"),
        ("最大射击延迟", "entry", "ShotDelayMax", "最大射击延迟（秒）"),
        ("射击后延迟", "entry", "PostShotDelay", "射击后等待时间（秒）")
    ]
    
    for i, (label, widget_type, key, desc) in enumerate(settings_list):
        create_setting_item(
            section, main_window, label, desc, widget_type, key,
            is_last=(i == len(settings_list) - 1), is_weapon_specific=True
        )
    main_window.update_weapon_settings_display()

def create_setting_item(parent, main_window, label_text, description, widget_type, key, is_last=False, is_weapon_specific=False):
    """创建单个设置项"""
    item_frame = ctk.CTkFrame(parent, fg_color="transparent")
    item_frame.pack(fill="x", padx=40, pady=(0, 30 if not is_last else 40))
    
    container = ctk.CTkFrame(item_frame, **SETTING_ITEM_STYLE)
    container.pack(fill="x")
    
    content_frame = ctk.CTkFrame(container, fg_color="transparent")
    content_frame.pack(fill="x", padx=25, pady=25)
    
    create_label_and_description(content_frame, label_text, description)
    create_widget(content_frame, main_window, widget_type, key, is_weapon_specific)

def create_label_and_description(parent, label_text, description):
    """创建设置项的标签和描述"""
    label_frame = ctk.CTkFrame(parent, fg_color="transparent")
    label_frame.pack(side="left", fill="x", expand=True)
    
    ctk.CTkLabel(
        label_frame, text=label_text, font=FONT_ITEM_LABEL,
        text_color=COLOR_TEXT_PRIMARY, anchor="w"
    ).pack(fill="x", pady=(0, 4))
    
    ctk.CTkLabel(
        label_frame, text=description, font=FONT_ITEM_DESCRIPTION,
        text_color=COLOR_TEXT_SECONDARY, anchor="w", wraplength=400
    ).pack(fill="x")

def create_widget(parent, main_window, widget_type, key, is_weapon_specific):
    """创建设置项的输入控件"""
    widget_frame = ctk.CTkFrame(parent, fg_color="transparent")
    widget_frame.pack(side="right", padx=(30, 0))

    if widget_type == "entry":
        widget = ctk.CTkEntry(widget_frame, justify="center", **ENTRY_STYLE)
        widget.bind("<FocusOut>", lambda e: main_window.save_settings())
        widget.bind("<Return>", lambda e: main_window.save_settings())
        
        if is_weapon_specific:
            if key == "ShotDelayMin": main_window.min_delay_entry = widget
            elif key == "ShotDelayMax": main_window.max_delay_entry = widget
            elif key == "PostShotDelay": main_window.post_shot_delay_entry = widget
        else:
            if key == "TriggerKey":
                main_window.trigger_key_entry = widget
                widget.insert(0, main_window.triggerbot.config['Trigger'].get('TriggerKey', ''))
        widget.pack()

    elif widget_type == "checkbox":
        var = ctk.BooleanVar(value=main_window.triggerbot.config['Trigger'].get(key, False))
        if key == "ToggleMode": main_window.toggle_mode_var = var
        elif key == "AttackOnTeammates": main_window.attack_teammates_var = var
        
        widget = ctk.CTkCheckBox(
            widget_frame, text="", variable=var,
            **CHECKBOX_STYLE,
            command=main_window.save_settings
        )
        widget.pack()

def create_section_frame(parent):
    """创建样式化分区框"""
    section = ctk.CTkFrame(parent, **SECTION_STYLE)
    section.pack(fill="x", pady=(0, 30))
    return section

def create_section_header(parent, title, subtitle):
    """创建分区标题"""
    header = ctk.CTkFrame(parent, fg_color="transparent")
    header.pack(fill="x", padx=40, pady=(40, 30))
    
    ctk.CTkLabel(
        header, text=title, font=FONT_SECTION_TITLE,
        text_color=COLOR_TEXT_PRIMARY, anchor="w"
    ).pack(side="left")
    
    ctk.CTkLabel(
        header, text=subtitle, font=FONT_SECTION_DESCRIPTION,
        text_color=COLOR_TEXT_SECONDARY, anchor="e"
    ).pack(side="right")
    return header
